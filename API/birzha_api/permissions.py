# birzha_api/permissions.py
from rest_framework import permissions

class IsOwnerOrReadOnly(permissions.BasePermission):
    """
    Разрешает редактирование объекта только его владельцу.
    Остальные могут только читать.
    """
    
    def has_object_permission(self, request, view, obj):
        # Разрешаем GET, HEAD, OPTIONS запросы всем
        if request.method in permissions.SAFE_METHODS:
            return True
        
        # Для остальных методов проверяем, является ли пользователь владельцем
        # Для разных моделей поле владельца может быть разным
        owner_field = None
        
        if hasattr(obj, 'provider'):  # Service
            owner_field = 'provider'
        elif hasattr(obj, 'customer'):  # Order
            owner_field = 'customer'
        elif hasattr(obj, 'user'):  # Review, Like
            owner_field = 'user'
        
        if owner_field:
            return getattr(obj, owner_field) == request.user
        
        # Если поле владельца не определено, разрешаем доступ только админам
        return request.user.is_staff

class IsAdminOrReadOnly(permissions.BasePermission):
    """
    Разрешает редактирование только администраторам.
    Остальные могут только читать.
    """
    
    def has_permission(self, request, view):
        # Разрешаем GET, HEAD, OPTIONS запросы всем
        if request.method in permissions.SAFE_METHODS:
            return True
        
        # Для остальных методов требуем права администратора
        return request.user and request.user.is_staff