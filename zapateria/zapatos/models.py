from django.db import models

# Create your models here.
class Zapato(models.Model):

    nombre = models.CharField(max_length=100)
    marca = models.CharField(max_length=100)
    talla = models.IntegerField()
    color = models.CharField(max_length=30)
    precio = models.DecimalField(max_digits=10, decimal_places=2)
    tipo = models.CharField(max_length=30)

    def __str__(self):
        return self.nombre