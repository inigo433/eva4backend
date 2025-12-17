from django.urls import path
from . import views

urlpatterns = [
    # Rutas del CRUD Tradicional
    path('', views.index, name='index'),
    path('reservas/', views.listar_reservas, name='listar_reservas'), 
    path('reservas/agregar/', views.agregar_reserva, name='agregar_reserva'),
    
    # Rutas de la API REST
    path('api/reservas/', views.reserva_list_api, name='reserva_list_api'), 
    path('api/reservas/<int:pk>/', views.reserva_detail_api, name='reserva_detail_api'), 
]