from django.contrib import admin
from import_export import resources
from import_export.admin import ImportExportModelAdmin
from import_export.formats import base_formats
from .models import Category, Service, Review, SupportMessage


class BaseResource(resources.ModelResource):
    """Базовый ресурс для экспорта/импорта"""
    class Meta:
        abstract = True
        skip_unchanged = True
        report_skipped = False
        exclude = ('id',)


class CategoryResource(BaseResource):
    class Meta(BaseResource.Meta):
        model = Category
        fields = ('name', 'description', 'created_at', 'updated_at')


class ServiceResource(BaseResource):
    class Meta(BaseResource.Meta):
        model = Service
        fields = ('provider__username', 'category__name', 'title', 'description', 'price', 'created_at', 'updated_at')


# class OrderResource(BaseResource):
#     class Meta(BaseResource.Meta):
#         model = Order
#         fields = ('customer__username', 'service__title', 'status', 'comment', 'created_at', 'updated_at')


class ReviewResource(BaseResource):
    class Meta(BaseResource.Meta):
        model = Review
        fields = ('user__username', 'service__title', 'rating', 'text', 'created_at', 'updated_at')


# class LikeResource(BaseResource):
#     class Meta(BaseResource.Meta):
#         model = Like
#         fields = ('user__username', 'review__id', 'created_at', 'updated_at')

class SupportMessageResource(BaseResource):
    class Meta(BaseResource.Meta):
        model = SupportMessage
        fields = ('id', 'name', 'email', 'phone', 'message', 'created_at')


@admin.register(SupportMessage)
class SupportMessageAdmin(ImportExportModelAdmin):
    resource_class = SupportMessageResource
    list_display = ('name', 'email', 'phone', 'message', 'created_at')


@admin.register(Category)
class CategoryAdmin(ImportExportModelAdmin):
    resource_class = CategoryResource
    list_display = ('name', 'created_at', 'updated_at')
    search_fields = ('name', 'description')
    list_filter = ('created_at',)


@admin.register(Service)
class ServiceAdmin(ImportExportModelAdmin):
    resource_class = ServiceResource
    list_display = ('title', 'provider', 'category', 'price', 'created_at')
    search_fields = ('title', 'description')
    list_filter = ('category', 'created_at', 'price')
    raw_id_fields = ('provider',)


# @admin.register(Order)
# class OrderAdmin(ImportExportModelAdmin):
#     resource_class = OrderResource
#     list_display = ('id', 'customer', 'service', 'status', 'created_at')
#     search_fields = ('comment',)
#     list_filter = ('status', 'created_at')
#     raw_id_fields = ('customer', 'service')


@admin.register(Review)
class ReviewAdmin(ImportExportModelAdmin):
    resource_class = ReviewResource
    list_display = ('id', 'user', 'service', 'rating', 'created_at')
    search_fields = ('text',)
    list_filter = ('rating', 'created_at')
    raw_id_fields = ('user', 'service')


# @admin.register(Like)
# class LikeAdmin(ImportExportModelAdmin):
#     resource_class = LikeResource
#     list_display = ('id', 'user', 'review')
#     list_filter = ('created_at',)
#     raw_id_fields = ('user', 'review')