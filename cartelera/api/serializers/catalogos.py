"""Serializers de catálogos

El contrato expone "categoria" y "etiquetas"; internamente el dominio
habla de "géneros" y "tags". Esta separación es intencional y se
explica en el README.
"""
from rest_framework import serializers

from cartelera.models import Genero, Tag
from cartelera.validators.genero import validar_nombre_genero
from cartelera.validators.tag import validar_nombre_tag


class GeneroSerializer(serializers.ModelSerializer):
    #Categoría del contrato: {id, nombre}

    nombre = serializers.CharField(
        validators=[validar_nombre_genero],
        error_messages={
            "required": "El nombre es obligatorio.",
            "blank": "El nombre no puede estar vacío.",
        },
    )

    class Meta:
        model = Genero
        fields = ("id", "nombre")


class TagSerializer(serializers.ModelSerializer):
    #Etiqueta del contrato: {id, nombre}

    nombre = serializers.CharField(
        validators=[validar_nombre_tag],
        error_messages={
            "required": "El nombre es obligatorio.",
            "blank": "El nombre no puede estar vacío.",
        },
    )

    class Meta:
        model = Tag
        fields = ("id", "nombre")