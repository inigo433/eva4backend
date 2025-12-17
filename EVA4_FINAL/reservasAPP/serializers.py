from rest_framework import serializers
from .models import Reserva

class ReservaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Reserva
        fields = '__all__'

class ReservaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Reserva
        fields = '__all__'

    # Validación adicional para la API (Criterio 3.1.3)
    def validate_cantidad_personas(self, value):
        if value < 1 or value > 15:
            raise serializers.ValidationError("La cantidad de personas debe estar entre 1 y 15.") [cite: 17]
        return value