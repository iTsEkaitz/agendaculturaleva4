"""Consultas de eventos: búsqueda, filtro, orden
Toda la lógica del queryset vive aquí; la vista solo la invoca.
Así la vista queda corta y los filtros son fáciles de testear.
"""
from django.db.models import Q, QuerySet

from cartelera.models import Evento


ORDENES_VALIDOS = {"titulo", "-titulo", "id", "-id"}


def listar_eventos(params, usuario) -> QuerySet[Evento]:
    #Aplica search, categoria, mios y ordering sobre el queryset base
    qs = Evento.objects.select_related("genero", "organizador").prefetch_related("tags")

    # Búsqueda libre en titulo, descripcion y lugar (case-insensitive)
    search = params.get("search")
    if search:
        qs = qs.filter(
            Q(titulo__icontains=search)
            | Q(descripcion__icontains=search)
            | Q(lugar__icontains=search)
        )

    # Filtro por categoría: un valor no numérico se ignora
    categoria = params.get("categoria")
    if categoria and categoria.isdigit():
        qs = qs.filter(genero_id=int(categoria))

    # Solo mis eventos: requiere token válido
    if params.get("mios") == "1" and getattr(usuario, "is_authenticated", False):
        qs = qs.filter(organizador=usuario)

    # Orden: por defecto título asc, cualquier valor raro cae a título asc.
    ordering = params.get("ordering") or "titulo"
    if ordering not in ORDENES_VALIDOS:
        ordering = "titulo"

    return qs.order_by(ordering)