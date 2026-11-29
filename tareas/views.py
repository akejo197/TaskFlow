from django.shortcuts import render, redirect
from .utilidades import cargar_tareas, guardar_tareas, generar_id, obtener_total_tareas, obtener_tareas_realizadas, obtener_tareas_pendientes


def home(request):
    return render(request, "tareas/home.html")


def listar_tareas(request):
    tareas = cargar_tareas()
    return render(request, "tareas/listar.html", {"tareas": tareas})


def agregar_tarea(request):
    if request.method == "POST":
        nombre_tarea = request.POST.get("nombre_tarea", "").strip()
        descripcion_tarea = request.POST.get("descripcion_tarea", "").strip()

        if nombre_tarea:
            tareas = cargar_tareas()
            tareas.append({
                "id": generar_id(tareas),
                "nombre_tarea": nombre_tarea,
                "descripcion_tarea": descripcion_tarea,
                "estado": False,
            })
            guardar_tareas(tareas)

        return redirect('listar_tareas')

    return render(request, "tareas/agregar.html")


def eliminar_tarea(request, id):
    if request.method == "POST":
        tareas = cargar_tareas()
        
        for tarea in tareas:
            if tarea["id"] == id:
                tareas.remove(tarea)
                break
            
    guardar_tareas(tareas)
    
    return redirect('listar_tareas')


def marcar_tarea(request, id):
    if request.method == "POST":
        tareas = cargar_tareas()
        for tarea in tareas:
            if tarea["id"] == id:
                tarea["estado"] = True
                break
        guardar_tareas(tareas)
    return redirect('listar_tareas')


def estadisticas(request):
    total_tareas = obtener_total_tareas()
    tareas_realizadas = obtener_tareas_realizadas()
    tareas_pendientes = obtener_tareas_pendientes()
    return render(request, "tareas/estadisticas.html",{"total_tareas": total_tareas, "tareas_realizadas": tareas_realizadas, "tareas_pendientes": tareas_pendientes})

