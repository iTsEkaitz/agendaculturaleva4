"""Registro de modelos en el admin (opcional pero suma presentación)."""
from django.contrib import admin

from .models import Evento, Genero, Tag


@admin.register(Genero)
class GeneroAdmin(admin.ModelAdmin):
    list_display = ("id", "nombre")
    search_fields = ("nombre",)


@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = ("id", "nombre")
    search_fields = ("nombre",)


@admin.register(Evento)
class EventoAdmin(admin.ModelAdmin):
    list_display = ("id", "titulo", "organizador", "genero", "lugar")
    list_filter = ("genero", "tags")
    search_fields = ("titulo", "descripcion", "lugar")
    filter_horizontal = ("tags",)