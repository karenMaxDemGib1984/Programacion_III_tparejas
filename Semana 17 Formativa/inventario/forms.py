# inventario/forms.py

from django import forms
from .models import Categoria, Producto

# Formulario para el Modelo Categoria
class CategoriaForm(forms.ModelForm):
    class Meta:
        model = Categoria
        fields = ['nombre']

# Formulario para el Modelo Producto
class ProductoForm(forms.ModelForm):
    class Meta:
        model = Producto
        # Asegúrate de incluir la clave foránea 'categoria'
        fields = ['nombre', 'precio', 'categoria']