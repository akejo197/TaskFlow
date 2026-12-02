import json
import random
from pathlib import Path
from django.conf import settings
from .models import Tarea




def obtener_total_tareas():
    return Tarea.objects.count()

def obtener_tareas_realizadas():
    return Tarea.objects.filter(estado=True).count()

def obtener_tareas_pendientes():
    
    return Tarea.objects.filter(estado=False).count()