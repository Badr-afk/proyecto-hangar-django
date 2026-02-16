from django.urls import path
from . import views

urlpatterns = [
    path('', views.lista_aviones, name='lista_aviones'),
    path('crear/', views.crear_avion, name='crear_avion'),
    path('editar/<int:id>/', views.editar_avion, name='editar_avion'),
    path('eliminar/<int:id>/', views.eliminar_avion, name='eliminar_avion'),
    path('mantenimiento/', views.lista_mantenimientos, name='lista_mantenimientos'),
    path('registro/', views.registro, name='registro'),
]