"""ViewSets y vistas de la API

Aquí viven TODOS los ViewSets y las vistas de autenticación:
- RegistroView, PerfilView  /auth/register/, /auth/profile/
- GeneroViewSet              /categorias/
- TagViewSet                 /etiquetas/
- EventoViewSet              /eventos/

Los serializers viven en cartelera/api/serializers/
La lógica de filtros vive en cartelera/selectors/
La lógica de escritura vive en cartelera/services/
"""
from django.db.models.deletion import ProtectedError
from rest_framework import generics, mixins, permissions, status, viewsets
from rest_framework.response import Response

# ─── Serializers ───
from cartelera.api.serializers.auth import PerfilSerializer, RegistroSerializer
from cartelera.api.serializers.catalogos import GeneroSerializer, TagSerializer
from cartelera.api.serializers.eventos import (
    EventoEscrituraSerializer,
    EventoLecturaSerializer,
)

# ─── Permisos, paginación, selectores, servicios ───
from cartelera.pagination.eventos import PaginacionEventos
from cartelera.permissions.evento import SoloDuenioEditaEvento
from cartelera.selectors.catalogos import listar_generos, listar_tags
from cartelera.selectors.eventos import listar_eventos
from cartelera.services.eventos import actualizar_evento, crear_evento


# ═══════════════════════════════════════════════════════
# AUTENTICACIÓN
# ═══════════════════════════════════════════════════════


class RegistroView(generics.CreateAPIView):
    #POST /auth/register/  201 con {id, username, email}

    serializer_class = RegistroSerializer
    permission_classes = [permissions.AllowAny]
    authentication_classes = []


class PerfilView(generics.RetrieveAPIView):
    #GET /auth/profile/  datos del usuario dueño del token

    serializer_class = PerfilSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_object(self):
        return self.request.user


# ═══════════════════════════════════════════════════════
# CATÁLOGOS 
# ═══════════════════════════════════════════════════════


class GeneroViewSet(
    mixins.ListModelMixin,
    mixins.CreateModelMixin,
    mixins.RetrieveModelMixin,
    mixins.UpdateModelMixin,
    mixins.DestroyModelMixin,
    viewsets.GenericViewSet,
):
    #Categorías del contrato

    serializer_class = GeneroSerializer
    pagination_class = None 

    def get_queryset(self):
        return listar_generos()

    def get_permissions(self):
        if self.action in ("list", "retrieve"):
            return [permissions.AllowAny()]
        return [permissions.IsAuthenticated()]

    def destroy(self, request, *args, **kwargs):
        # DELETE /categorias/{id}/ 204, o 409 si tiene eventos
        instancia = self.get_object()
        try:
            instancia.delete()
            return Response(status=status.HTTP_204_NO_CONTENT)
        except ProtectedError:
            return Response(
                {"detail": "No se puede eliminar: la categoría tiene eventos asociados."},
                status=status.HTTP_409_CONFLICT,
            )


class TagViewSet(
    mixins.ListModelMixin,
    mixins.CreateModelMixin,
    viewsets.GenericViewSet,
):
    #Etiquetas del contrato (modelo Tag)

    serializer_class = TagSerializer
    pagination_class = None

    def get_queryset(self):
        return listar_tags()

    def get_permissions(self):
        if self.action == "list":
            return [permissions.AllowAny()]
        return [permissions.IsAuthenticated()]


# ═══════════════════════════════════════════════════════
# EVENTOS
# ═══════════════════════════════════════════════════════


class EventoViewSet(
    mixins.ListModelMixin,
    mixins.CreateModelMixin,
    mixins.RetrieveModelMixin,
    mixins.UpdateModelMixin,
    mixins.DestroyModelMixin,
    viewsets.GenericViewSet,
):
    #Lista, crea, detalle, edita (PUT/PATCH) y elimina (DELETE)

    pagination_class = PaginacionEventos

    def get_queryset(self):
        return listar_eventos(self.request.query_params, self.request.user)

    def get_serializer_class(self):
        if self.action in ("create", "update", "partial_update"):
            return EventoEscrituraSerializer
        return EventoLecturaSerializer

    def get_permissions(self):
        if self.action in ("list", "retrieve"):
            return [permissions.AllowAny()]
        if self.action in ("update", "partial_update", "destroy"):
            return [permissions.IsAuthenticated(), SoloDuenioEditaEvento()]
        return [permissions.IsAuthenticated()]

    def create(self, request, *args, **kwargs):
        escritura = self.get_serializer(data=request.data)
        escritura.is_valid(raise_exception=True)
        evento = crear_evento(escritura, request.user)
        return Response(
            EventoLecturaSerializer(evento).data,
            status=status.HTTP_201_CREATED,
        )

    def update(self, request, *args, **kwargs):
        parcial = kwargs.pop("partial", False)
        instancia = self.get_object()
        escritura = EventoEscrituraSerializer(
            instancia, data=request.data, partial=parcial
        )
        escritura.is_valid(raise_exception=True)
        evento = actualizar_evento(escritura)
        return Response(EventoLecturaSerializer(evento).data)