# birzha_api/urls.py
from rest_framework.routers import DefaultRouter
from django.urls import path, include
from .views import CategoryViewSet, ServiceViewSet, ReviewViewSet, ReportViewSet, RegisterView, CurrentUserView, SupportMessageViewSet

router = DefaultRouter()
router.register(r'categories', CategoryViewSet)
router.register(r'services', ServiceViewSet)
# router.register(r'orders', OrderViewSet)
router.register(r'reviews', ReviewViewSet)
router.register(r'reports', ReportViewSet, basename='report')
router.register(r'support/messages', SupportMessageViewSet, basename='support-message')


urlpatterns = [
    path('', include(router.urls)),
    path('auth/user/', CurrentUserView.as_view(), name='current_user'),
    path('auth/register/', RegisterView.as_view(), name='auth-register'),
]