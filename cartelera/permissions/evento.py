"""Permisos personalizados para eventos"""

from rest_framework.permissions import SAFE_METHODS, BasePermission


class SoloDuenioEditaEvento(BasePermission):
    #GET/HEAD/OPTIONS libres; escritura solo para el organizador

    message = "Solo el organizador puede modificar o eliminar este evento."

    def has_object_permission(self, request, view, obj):
        if request.method in SAFE_METHODS:
            return True
        return obj.organizador_id == request.user.id