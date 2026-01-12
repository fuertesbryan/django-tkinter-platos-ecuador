from django.contrib import admin
from .models import PlatoTipico

@admin.register(PlatoTipico)
class PlatoTipicoAdmin(admin.ModelAdmin):

    list_display = [
        'nombre', 
        'region', 
        'precio_aproximado', 
        'dificultad',
        'es_vegetariano',
        'tiempo_preparacion'
    ]
    
    list_filter = [
        'region', 
        'dificultad', 
        'es_vegetariano',
        'fecha_registro'
    ]
    
    search_fields = [
        'nombre', 
        'descripcion', 
        'ingredientes'
    ]
    
    fieldsets = (
        ('Información Básica', {
            'fields': ('nombre', 'descripcion', 'region')
        }),
        ('Detalles de Preparación', {
            'fields': ('ingredientes', 'tiempo_preparacion', 'dificultad')
        }),
        ('Información Adicional', {
            'fields': ('precio_aproximado', 'es_vegetariano')
        }),
    )
    
    readonly_fields = ['fecha_registro', 'ultima_actualizacion']
    
    list_per_page = 20
    
    ordering = ['nombre']