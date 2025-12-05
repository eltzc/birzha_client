from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import path, include
from rest_framework import permissions
from drf_yasg.views import get_schema_view
from drf_yasg import openapi
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)


api_info = openapi.Info(
    title="Биржа Услуг API",
    default_version='v1',
    description="Документация API для биржи услуг",
    contact=openapi.Contact(email="support@example.com"),
    license=openapi.License(name="MIT"),
)

# Расширенная конфигурация schema_view с отключением аутентификации
schema_view = get_schema_view(
    openapi.Info(
        title="Биржа Услуг API",
        default_version='v1',
        description="Документация API для биржи услуг",
        contact=openapi.Contact(email="support@example.com"),
        license=openapi.License(name="MIT"),
    ),
    public=True,
    permission_classes=[permissions.AllowAny],
    authentication_classes=[]  # Явно отключаем аутентификацию для документации
)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include('birzha_api.urls')),
    
    # JWT endpoints
    path('api/auth/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/auth/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    
    # Swagger и ReDoc с исправленными маршрутами
    path('swagger<format>/', schema_view.without_ui(cache_timeout=0), name='schema-json'),
    path('swagger/', schema_view.with_ui('swagger', cache_timeout=0), name='schema-swagger-ui'),
    path('redoc/', schema_view.with_ui('redoc', cache_timeout=0), name='schema-redoc'),
]



if settings.DEBUG:
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)