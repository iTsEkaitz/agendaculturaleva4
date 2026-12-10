"""Manejador global de excepciones para la API.

Objetivo del contrato:
- 400 → claves por campo con lista de mensajes (lo hace DRF solo).
- 401 → {"detail": "..."} (lo hace DRF solo con JWTAuthentication).
- 403 → {"detail": "..."} (lo hace DRF solo con PermissionDenied).
- 404 → {"detail": "..."} (lo hace DRF solo con NotFound).
- 409 → {"detail": "..."} (lo forzamos aquí: ProtectedError → 409).

Cualquier excepción no controlada se devuelve como 500 en JSON,
nunca como HTML, para que el verificador del front no falle por
"la API respondió sin un JSON válido".
"""

from django.db.models.deletion import ProtectedError
from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import exception_handler as manejador_drf


def manejador_excepciones(exc, context):
    # manejador global de excepciones para la API, que extiende el manejador de DRF.
    respuesta = manejador_drf(exc, context)

    #ProtectedError
    if respuesta is None and isinstance(exc, ProtectedError):
        return Response(
            {"detail": "No se puede eliminar: el recurso tiene elementos asociados."},
            status=status.HTTP_409_CONFLICT,
        )

    #Cualquier otra excepción no controlada → 500 en JSON.
    if respuesta is None:
        return Response(
            {"detail": "Error interno del servidor."},
            status=status.HTTP_500_INTERNAL_SERVER_ERROR,
        )

    return respuesta