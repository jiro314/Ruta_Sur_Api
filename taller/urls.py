from django.urls import path
from .views import (
    ClienteListCreateView,
    ClienteDetailView,
    CategoriaServicioListCreateView,
    CategoriaServicioDetailView,
    VehiculoListCreateView,
    VehiculoDetailView,
    OrdenTrabajoListCreateView,
    OrdenTrabajoDetailView,
)

urlpatterns = [
    path('clientes/', ClienteListCreateView.as_view(), name='cliente-list-create'),
    path('clientes/<int:pk>/', ClienteDetailView.as_view(), name='cliente-detail'),
    path('categorias/', CategoriaServicioListCreateView.as_view(), name='categoria-list-create'),
    path('categorias/<int:pk>/', CategoriaServicioDetailView.as_view(), name='categoria-detail'),
    path('vehiculos/', VehiculoListCreateView.as_view(), name='vehiculo-list-create'),
    path('vehiculos/<int:pk>/', VehiculoDetailView.as_view(), name='vehiculo-detail'),
    path('ordenes/', OrdenTrabajoListCreateView.as_view(), name='orden-list-create'),
    path('ordenes/<int:pk>/', OrdenTrabajoDetailView.as_view(), name='orden-detail'),
]