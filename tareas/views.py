from django.shortcuts import render, redirect
from .utilidades import obtener_total_tareas, obtener_tareas_realizadas, obtener_tareas_pendientes
from .models import Tarea
from django.shortcuts import get_object_or_404, redirect



def home(request):
    return render(request, "tareas/home.html")


def listar_tareas(request):
    tareas = Tarea.objects.all().order_by("-fecha_creacion")
    return render(request, "tareas/listar.html", {"tareas": tareas})


def agregar_tarea(request):

    if request.method == "POST":

        nombre_tarea = request.POST.get(
            "nombre_tarea", ""
        ).strip()

        descripcion_tarea = request.POST.get(
            "descripcion_tarea", ""
        ).strip()

        try:

            if len(nombre_tarea) < 4:
                raise ValueError(
                    "El nombre de la tarea debe tener al menos 4 caracteres"
                )

            Tarea.objects.create(
                nombre_tarea=nombre_tarea,
                descripcion_tarea=descripcion_tarea,
                estado=False
            )

            return redirect("listar_tareas")

        except ValueError as e:

            return render(
                request,
                "tareas/agregar.html",
                {"error": str(e)}
            )

    return render(request, "tareas/agregar.html")


def eliminar_tarea(request, id):
    if request.method == "POST":
        Tarea.objects.filter(id=id).delete()
    
    return redirect('listar_tareas')


def marcar_tarea(request, id):
    if request.method == "POST":
        tarea = get_object_or_404(Tarea, id=id)
        tarea.estado = True
        tarea.save()
    return redirect('listar_tareas')


def estadisticas(request):
    total_tareas = obtener_total_tareas()
    tareas_realizadas = obtener_tareas_realizadas()
    tareas_pendientes = obtener_tareas_pendientes()
    return render(request, "tareas/estadisticas.html",{"total_tareas": total_tareas, "tareas_realizadas": tareas_realizadas, "tareas_pendientes": tareas_pendientes})

def panel_frontend(request):
    return render(request, "tareas/panel_frontend.html")