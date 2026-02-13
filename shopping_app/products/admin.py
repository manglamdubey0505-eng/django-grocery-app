from django.contrib import admin

# Category admin
from .models import Category, Product
@admin.register(Category)
class categoryAdmin(admin.ModelAdmin):
    list_display=('name',)
    search_fields=('name',)

# Product admin
@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'price', 'stock', 'is_available')
    list_filter = ('category', 'is_available')
    search_fields = ('name',)
    list_editable = ('price', 'stock', 'is_available')



