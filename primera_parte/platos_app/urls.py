from django.urls import path
from . import views

app_name = 'platos'

urlpatterns = [
    path('', views.lista_platos, name='lista_platos'),
    path('plato/<int:pk>/', views.detalle_plato, name='detalle_plato'),
]