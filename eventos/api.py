from rest_framework import filters, generics, mixins, permissions, status, viewsets
from rest_framework.response import Response

from .models import Categoria, Etiqueta, Evento
from .pagination import PaginacionEventos
from .permisos import EsOrganizadorOLectura
from .serializers import (CategoriaSerializer, EtiquetaSerializer, EventoSerializer,
                          RegistroSerializer, UsuarioSerializer)


# ---------- Categorías y etiquetas ----------

class CategoriaViewSet(viewsets.ModelViewSet):
    queryset = Categoria.objects.order_by('nombre')
    serializer_class = CategoriaSerializer

    def destroy(self, request, *args, **kwargs):
        categoria = self.get_object()
        if categoria.eventos.exists():
            return Response({'detail': 'La categoría tiene eventos asociados y no se puede eliminar.'},
                            status=status.HTTP_409_CONFLICT)
        categoria.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


class EtiquetaViewSet(mixins.ListModelMixin, mixins.CreateModelMixin, viewsets.GenericViewSet):
    queryset = Etiqueta.objects.order_by('nombre')
    serializer_class = EtiquetaSerializer


# ---------- Eventos ----------

class EventoViewSet(viewsets.ModelViewSet):
    serializer_class = EventoSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly, EsOrganizadorOLectura]
    pagination_class = PaginacionEventos
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['titulo', 'descripcion', 'lugar']
    ordering_fields = ['titulo', 'id']
    ordering = ['titulo']

    def get_queryset(self):
        eventos = Evento.objects.select_related('categoria', 'organizador').prefetch_related('etiquetas')

        categoria = self.request.query_params.get('categoria')
        if categoria and categoria.isdigit():
            eventos = eventos.filter(categoria_id=categoria)

        if self.request.query_params.get('mios') == '1' and self.request.user.is_authenticated:
            eventos = eventos.filter(organizador=self.request.user)

        return eventos

    def perform_create(self, serializer):
        serializer.save(organizador=self.request.user)


# ---------- Usuarios ----------

class RegistroView(generics.CreateAPIView):
    serializer_class = RegistroSerializer
    permission_classes = [permissions.AllowAny]


class PerfilView(generics.RetrieveAPIView):
    serializer_class = UsuarioSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_object(self):
        return self.request.user
