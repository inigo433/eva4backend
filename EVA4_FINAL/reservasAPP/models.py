from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator

class Reserva(models.Model):
    ESTADOS = [
        ('RESERVADO', 'RESERVADO'),
        ('COMPLETADA', 'COMPLETADA'),
        ('ANULADA', 'ANULADA'),
        ('NO ASISTEN', 'NO ASISTEN'),
    ]

    nombre = models.CharField(max_length=100)
    telefono = models.CharField(max_length=20)
    fecha = models.DateField()
    hora = models.TimeField()
    cantidad_personas = models.IntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(15)]
    )
    estado = models.CharField(max_length=20, choices=ESTADOS)
    observacion = models.TextField(blank=True, null=True) # Único campo opcional [cite: 17]

    def __str__(self):
        return f"{self.nombre} - {self.fecha}"