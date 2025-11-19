# inventario/models.py

from django.db import models

class Categoria(models.Model):
    """
    Modelo para representar las categorías de productos.
    """
    nombre = models.CharField(max_length=100, unique=True)
    
    class Meta:
        verbose_name_plural = "Categorías"

    def __str__(self):
        return self.nombre

class Producto(models.Model):
    """
    Modelo para representar los productos. Relacionado con Categoria.
    """
    nombre = models.CharField(max_length=150)
    precio = models.DecimalField(max_digits=10, decimal_places=2)
    
    # ForeignKey establece la relación Uno-a-Muchos: Muchos Productos pueden 
    # pertenecer a una Categoria.
    categoria = models.ForeignKey(
        Categoria, 
        on_delete=models.CASCADE, 
        related_name='productos'
    )
    
    def __str__(self):
        return f"{self.nombre} ({self.categoria.nombre})"
