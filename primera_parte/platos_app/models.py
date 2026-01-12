from django.db import models

class PlatoTipico(models.Model):
    REGIONES = [
        ('COSTA', 'Costa'),
        ('SIERRA', 'Sierra'),
        ('AMAZONIA', 'Amazonía'),
        ('INSULAR', 'Insular'),
    ]
    
    nombre = models.CharField(max_length=200, verbose_name="Nombre del Plato")
    descripcion = models.TextField(verbose_name="Descripción")
    region = models.CharField(
        max_length=20, 
        choices=REGIONES, 
        verbose_name="Región de Origen"
    )
    ingredientes = models.TextField(verbose_name="Ingredientes Principales")
    precio_aproximado = models.DecimalField(
        max_digits=6, 
        decimal_places=2, 
        verbose_name="Precio Aproximado (USD)"
    )
    tiempo_preparacion = models.IntegerField(
        verbose_name="Tiempo de Preparación (minutos)"
    )
    dificultad = models.CharField(
        max_length=20,
        choices=[
            ('FACIL', 'Fácil'),
            ('MEDIA', 'Media'),
            ('DIFICIL', 'Difícil')
        ],
        default='MEDIA',
        verbose_name="Dificultad"
    )
    es_vegetariano = models.BooleanField(
        default=False, 
        verbose_name="¿Es Vegetariano?"
    )
    fecha_registro = models.DateTimeField(
        auto_now_add=True, 
        verbose_name="Fecha de Registro"
    )
    ultima_actualizacion = models.DateTimeField(
        auto_now=True, 
        verbose_name="Última Actualización"
    )
    
    class Meta:
        verbose_name = "Plato Típico"
        verbose_name_plural = "Platos Típicos"
        ordering = ['nombre']
    
    def __str__(self):
        return f"{self.nombre} - {self.get_region_display()}"
    
    def get_precio_formateado(self):
        return f"${self.precio_aproximado:.2f}"