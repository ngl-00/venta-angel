from django.contrib import admin
from .models import Product

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ['nombre', 'precio', 'descripcion_corta', 'fecha_creacion']
    list_filter = ['fecha_creacion']
    search_fields = ['nombre', 'descripcion_corta', 'descripcion_completa']
    ordering = ['-fecha_creacion']