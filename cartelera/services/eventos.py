"""Operaciones de escritura de eventos, separadas del transporte HTTP.
Así, si mañana hay que enviar una notificación al crear un evento,
se agrega aquí sin tocar la vista.
"""

from cartelera.models import Evento


def crear_evento(serializer, usuario) -> Evento:
    #Crea el evento con el organizador tomado del token
    return serializer.save(organizador=usuario)


def actualizar_evento(serializer) -> Evento:
    #Aplica PUT/PATCH y devuelve el evento actualizado
    return serializer.save()