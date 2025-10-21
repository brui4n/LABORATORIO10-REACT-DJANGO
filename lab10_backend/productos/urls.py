from django.urls import path
from . import views

urlpatterns = [
    path('listar/', views.listar_productos),
    path('agregar/', views.agregar_producto),
]