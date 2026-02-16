from django.db import models
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError
from django.utils import timezone


class Servicio(models.Model):
    nombre = models.CharField(max_length=100)
    precio = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return self.nombre


class Avion(models.Model):
    propietario = models.ForeignKey(User, on_delete=models.CASCADE)
    matricula = models.CharField(max_length=20, unique=True)
    modelo = models.CharField(max_length=50)
    fecha_fabricacion = models.DateField()
    en_vuelo = models.BooleanField(default=False)

    def __str__(self):
        return self.matricula


class OrdenTrabajo(models.Model):
    avion = models.ForeignKey(Avion, on_delete=models.CASCADE)
    servicios = models.ManyToManyField(Servicio)
    fecha_programada = models.DateTimeField(default=timezone.now)
    completado = models.BooleanField(default=False)

    def clean(self):
        if self.avion.en_vuelo:
            raise ValidationError(
                "No se pueden programar servicios si el avión está en vuelo."
            )

    def costo_total(self):
        # Suma el precio de todos los servicios relacionados (M2M)
        total = sum(servicio.precio for servicio in self.servicios.all())
        return total
