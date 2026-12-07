from rest_framework import viewsets
from rest_framework.permissions import AllowAny

from .models import Tarea
from .serializers import TareaSerializer


class TareaViewSet(viewsets.ModelViewSet):

    queryset = Tarea.objects.all()

    serializer_class = TareaSerializer

    permission_classes = [AllowAny]

    def get_queryset(self):

        queryset = Tarea.objects.all().order_by("-fecha_creacion")

        estado = self.request.query_params.get("estado")

        if estado == "pendiente":
            queryset = queryset.filter(estado=False)

        elif estado == "realizada":
            queryset = queryset.filter(estado=True)

        return queryset