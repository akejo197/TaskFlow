from rest_framework import serializers
from .models import Tarea


class TareaSerializer(serializers.ModelSerializer):

    class Meta:
        model = Tarea

        fields = [
            "id",
            "nombre_tarea",
            "descripcion_tarea",
            "estado",
            "fecha_creacion"
        ]

        read_only_fields = [
            "id",
            "fecha_creacion"
        ]

    def validate_nombre_tarea(self, value):
        limpio = value.strip()

        if len(limpio) < 3:
            raise serializers.ValidationError(
                "El nombre de la tarea debe tener al menos 3 caracteres."
            )

        return limpio

    def validate_descripcion_tarea(self, value):
        limpio = value.strip()

        if len(limpio) < 5:
            raise serializers.ValidationError(
                "La descripción debe tener al menos 5 caracteres."
            )

        return limpio