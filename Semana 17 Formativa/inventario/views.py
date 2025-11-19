# inventario/views.py

from django.shortcuts import render, redirect, get_object_or_404
from .models import Categoria, Producto
from .forms import CategoriaForm, ProductoForm

# Vistas para el Modelo Categoria
# ----------------------------------------------------------------------

# 1. Vista para mostrar los datos de la tabla Categoria
def categoria_list(request):
    categorias = Categoria.objects.all()
    context = {'categorias': categorias}
    return render(request, 'inventario/categoria_list.html', context)

# 2. Vista para ingresar datos de Categoria usando forms
def categoria_create(request):
    if request.method == 'POST':
        form = CategoriaForm(request.POST)
        if form.is_valid():
            form.save()
            # Redirige a la lista después de guardar
            return redirect('categoria_list') 
    else:
        form = CategoriaForm()
    
    context = {'form': form, 'titulo': 'Crear Nueva Categoría'}
    return render(request, 'inventario/categoria_form.html', context)


# Vistas para el Modelo Producto
# ----------------------------------------------------------------------

# 1. Vista para mostrar los datos de la tabla Producto
def producto_list(request):
    # Usamos select_related para cargar la categoría en la misma consulta
    productos = Producto.objects.select_related('categoria').all() 
    context = {'productos': productos}
    return render(request, 'inventario/producto_list.html', context)

# 2. Vista para ingresar datos de Producto usando forms
def producto_create(request):
    if request.method == 'POST':
        form = ProductoForm(request.POST)
        if form.is_valid():
            form.save()
            # Redirige a la lista después de guardar
            return redirect('producto_list') 
    else:
        form = ProductoForm()
        
    context = {'form': form, 'titulo': 'Crear Nuevo Producto'}
    return render(request, 'inventario/producto_form.html', context)
# inventario/views.py (agregar al final)

def index(request):
    """
    Vista que sirve como página de inicio y menú de navegación.
    """
    return render(request, 'inventario/index.html')
