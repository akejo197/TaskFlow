from django.contrib import admin
from django.urls import path, include
from tareas.views import home
from rest_framework.routers import DefaultRouter
from tareas.api_views import TareaViewSet

router = DefaultRouter()
router.register("tareas", TareaViewSet, basename="tarea")

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home),
    path('tareas/', include('tareas.urls')),
    path('__reload__/', include('django_browser_reload.urls')),
    path('api/', include(router.urls))
]