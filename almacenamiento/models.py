from django.db import models


class Contenedor(models.Model):
    CATEGORIAS = [
        ('S', 'S'),
        ('M', 'M'),
        ('L', 'L'),
        ('XL', 'XL'),
    ]

    nombre = models.CharField(max_length=100)
    categoria = models.CharField(max_length=2, choices=CATEGORIAS, default='S')
    cantidad = models.PositiveIntegerField(default=1)
    fecha = models.DateField()
    fecha_ingreso = models.DateField(auto_now_add=True)

    def __str__(self):
        return self.nombre
