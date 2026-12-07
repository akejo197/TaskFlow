from django.db import models
import random

def generar_id():
    while True:
        nuevo_id = random.randint(100000, 999999)
        if not Tarea.objects.filter(id=nuevo_id).exists():
            return nuevo_id

class Tarea(models.Model):
    id = models.IntegerField(
        primary_key=True,
        default=generar_id,
        editable=False
    )
    nombre_tarea = models.CharField(max_length=100)
    descripcion_tarea = models.TextField(blank=False)
    estado = models.BooleanField(default=False)
    fecha_creacion = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.nombre_tarea