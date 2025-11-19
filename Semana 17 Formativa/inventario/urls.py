# inventario/urls.py

from django.urls import path
from . import views 

urlpatterns = [
    # NUEVA URL DE INICIO: Cuando el path es vacío, usa la vista 'index'
    path('', views.index, name='index'), 
    
    # URLs para Categoria
    path('categorias/', views.categoria_list, name='categoria_list'), 
    path('categorias/nuevo/', views.categoria_create, name='categoria_create'), 
    
    # URLs para Producto
    path('productos/', views.producto_list, name='producto_list'), 
    path('productos/nuevo/', views.producto_create, name='producto_create'),
]