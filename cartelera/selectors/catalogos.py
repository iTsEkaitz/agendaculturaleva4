"""Consultas de solo lectura para catálogos"""

from django.db.models import QuerySet

from cartelera.models import Genero, Tag


def listar_generos() -> QuerySet[Genero]:
    #Devuelve todos los géneros ordenados por nombre
    return Genero.objects.all().order_by("nombre")


def listar_tags() -> QuerySet[Tag]:
    #Devuelve todos los tags ordenados por nombre
    return Tag.objects.all().order_by("nombre")