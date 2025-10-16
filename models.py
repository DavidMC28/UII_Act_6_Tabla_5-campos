from django.db import models


# Create your models here.
from django.db import models

class Venta(models.Model):
    nombre = models.CharField(max_length=100)
    producto = models.CharField(max_length=100)
    fecha_compra = models.DateField()
    
    def __str__(self):
        return self.nombre
    class Meta:
        verbose_name = "venta"
        verbose_name_plural = "ventas"
        ordering = ['producto', 'nombre'] # Ordenar por apellido y luego por nombre 