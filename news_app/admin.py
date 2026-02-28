from django.contrib import admin
from .models import Category, Post, Advertisement


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name']


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ['title', 'Category', 'createtime', 'has_image']
    list_filter = ['Category', 'createtime']
    search_fields = ['title', 'content']

    def has_image(self, obj):
        return bool(obj.image_url)

    has_image.boolean = True
    has_image.short_description = 'Есть фото'


@admin.register(Advertisement)
class AdvertisementAdmin(admin.ModelAdmin):
    list_display = ['title', 'position', 'is_active', 'priority']
    list_filter = ['position', 'is_active']
    search_fields = ['title']