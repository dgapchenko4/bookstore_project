from django.contrib import admin
from .models import Category, Brand, Product

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['id', 'name']
    search_fields = ['name']

@admin.register(Brand)
class BrandAdmin(admin.ModelAdmin):
    list_display = ['id', 'name']
    search_fields = ['name']

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    ...
    #list_display = [
        #'id', 'article', 'name', 'category', 'brand', 
        #'price', 'discount', 'quantity', 'created_at'
    #]
    # list_filter = ['category', 'brand', 'created_at']
    # search_fields = ['name', 'article', 'description']
    # readonly_fields = ['created_at', 'updated_at']
