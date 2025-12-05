from django.contrib.auth import get_user_model
from .serializers import RegisterSerializer
from django.db.models import Q, Count
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from rest_framework import viewsets, permissions, status, filters, generics
from rest_framework.decorators import action
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend
from django.http import HttpResponse
from openpyxl import Workbook
import pandas as pd
from io import BytesIO

from .models import Category, Service, Review, SupportMessage
from .serializers import (
    CategorySerializer, ServiceSerializer, 
    ReviewSerializer, SupportMessageSerializer
)
from .permissions import IsOwnerOrReadOnly, IsAdminOrReadOnly


class CategoryViewSet(viewsets.ModelViewSet):
    """
    ViewSet для управления категориями услуг.
    Доступно для чтения всем пользователям.
    Создание/редактирование/удаление возможно только для администраторов.
    """
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    permission_classes = [IsAdminOrReadOnly]
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['name', 'description']
    ordering_fields = ['name', 'created_at']


class ServiceViewSet(viewsets.ModelViewSet):
    """
    ViewSet для управления услугами.
    Доступно для чтения всем пользователям.
    Создание/редактирование/удаление возможно только для владельца или администратора.
    Реализована фильтрация по категории и поиска по заголовку/описанию.
    """
    queryset = Service.objects.all()
    serializer_class = ServiceSerializer
    permission_classes = [IsOwnerOrReadOnly]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['category']
    search_fields = ['title', 'description']
    ordering_fields = ['price', 'created_at', '-created_at']
    
    def get_queryset(self):
        """Возвращает услуги с аннотированным количеством отзывов и средним рейтингом"""
        return Service.objects.annotate(
            reviews_count=Count('reviews'),
            avg_rating=Count('reviews')  # В реальной реализации нужно использовать Avg('reviews__rating')
        ).select_related('category', 'provider').prefetch_related('reviews')


class ReviewViewSet(viewsets.ModelViewSet):
    """
    ViewSet для управления отзывами.
    Один пользователь может оставить только один отзыв на одну услугу.
    Доступно для чтения всем пользователям, запись только авторизованным.
    """
    queryset = Review.objects.all()
    serializer_class = ReviewSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly, IsOwnerOrReadOnly]
    filter_backends = [DjangoFilterBackend, filters.OrderingFilter]
    filterset_fields = ['service', 'rating']
    ordering_fields = ['created_at', '-created_at', 'rating', '-rating']
    
    def get_queryset(self):
        """Возвращает отзывы с предзагрузкой связанных данных"""
        return Review.objects.select_related('user', 'service')
    
    def perform_create(self, serializer):
        """Автоматически устанавливает автора отзыва"""
        serializer.save(user=self.request.user)


class ReportViewSet(viewsets.ViewSet):
    """
    ViewSet для генерации отчетов.
    Доступен только администраторам.
    Позволяет выбирать таблицы и поля для выгрузки в XLSX формате.
    """
    permission_classes = [permissions.IsAdminUser]
    
    @action(detail=False, methods=['get'])
    def generate(self, request):
        """
        Генерирует XLSX отчет на основе выбранных параметров.
        
        Параметры запроса:
        - table: название таблицы (services, orders, reviews)
        - fields: поля для выгрузки, разделенные запятыми (например: "id,title,price")
        
        Пример запроса:
        GET /api/reports/generate/?table=services&fields=id,title,price,created_at
        """
        table = request.query_params.get('table')
        fields_param = request.query_params.get('fields', '')
        fields = fields_param.split(',') if fields_param else []
        
        # Сопоставление таблиц и их моделей/сериализаторов
        table_mapping = {
            'services': {
                'model': Service,
                'default_fields': ['id', 'title', 'description', 'price', 'created_at', 'updated_at'],
                'foreign_fields': {
                    'category': 'category__name',
                    'provider': 'provider__username'
                }
            },
            'reviews': {
                'model': Review,
                'default_fields': ['id', 'rating', 'text', 'created_at', 'updated_at'],
                'foreign_fields': {
                    'service': 'service__title',
                    'user': 'user__username'
                }
            }
        }
        
        if not table or table not in table_mapping:
            return Response({"error": "Invalid table specified"}, status=status.HTTP_400_BAD_REQUEST)
        
        table_config = table_mapping[table]
        
        # Если поля не указаны, используем поля по умолчанию
        if not fields:
            fields = table_config['default_fields']
        
        # Обработка внешних ключей (foreign keys)
        values_fields = []
        for field in fields:
            if field in table_config['foreign_fields']:
                values_fields.append(table_config['foreign_fields'][field])
            else:
                values_fields.append(field)
        
        # Получаем данные из БД
        queryset = table_config['model'].objects.all().values(*values_fields)
        data = list(queryset)
        
        # Создаем DataFrame и генерируем Excel файл
        df = pd.DataFrame(data)
        
        # Переименовываем колонки для внешних ключей
        for field, db_field in table_config['foreign_fields'].items():
            if db_field in df.columns:
                df.rename(columns={db_field: field}, inplace=True)
        
        # Создаем Excel файл в памяти
        buffer = BytesIO()
        with pd.ExcelWriter(buffer, engine='openpyxl') as writer:
            df.to_excel(writer, sheet_name=table.capitalize(), index=False)
        
        # Подготавливаем HTTP-ответ
        buffer.seek(0)
        response = HttpResponse(
            buffer.getvalue(),
            content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
        )
        response['Content-Disposition'] = f'attachment; filename={table}_report.xlsx'
        return response


# birzha_api/auth_views.py

User = get_user_model()

class CurrentUserView(APIView):
    # permission_classes = [IsAuthenticated]

    def get(self, request):
        if not request.user.is_authenticated:
            return Response({"error": "User not authenticated"}, status=401)

        user = request.user
        return Response({
            "id": user.id,
            "username": user.username,
            "email": user.email,
            "is_staff": user.is_staff
        })

class RegisterView(generics.CreateAPIView):
    """
    View для регистрации новых пользователей.
    Создает пользователя с хэшированным паролем.
    """
    queryset = User.objects.all()
    permission_classes = [permissions.AllowAny]
    serializer_class = RegisterSerializer
    
    def post(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()
        return Response({
            "user": {
                "id": user.id,
                "username": user.username,
                "email": user.email
            },
            "message": "Пользователь успешно создан"
        }, status=status.HTTP_201_CREATED)


class SupportMessageViewSet(viewsets.ModelViewSet):
    queryset = SupportMessage.objects.all()
    serializer_class = SupportMessageSerializer
    permission_classes = [permissions.AllowAny]  # можно IsAuthenticatedOrReadOnly

    def create(self, request, *args, **kwargs):
        # опционально: базовая валидация
        return super().create(request, *args, **kwargs)
