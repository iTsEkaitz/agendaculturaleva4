"""Serializers de eventos: lectura y escritura

Se usan DOS serializers:
- EventoLecturaSerializer  → salida
- EventoEscrituraSerializer → entrada 

El organizador NUNCA se recibe del cliente: la vista lo inyecta
desde request.user con `serializer.save(organizador=usuario)`.
"""
from rest_framework import serializers

from cartelera.models import Evento, Genero, Tag
from cartelera.validators.evento import (
    validar_descripcion,
    validar_lugar,
    validar_titulo,
)


# ─── Serializers "breves" para anidar en la salida ───


class GeneroBreveSerializer(serializers.ModelSerializer):
    #Se anida en EventoLecturaSerializer.categoria_detalle

    class Meta:
        model = Genero
        fields = ("id", "nombre")
        read_only_fields = fields


class TagBreveSerializer(serializers.ModelSerializer):
    #Se anida en EventoLecturaSerializer.etiquetas_detalle

    class Meta:
        model = Tag
        fields = ("id", "nombre")
        read_only_fields = fields


# ─── Salida ───


class EventoLecturaSerializer(serializers.ModelSerializer):
    """Salida exacta del contrato:

    id, titulo, descripcion, lugar,
    categoria, categoria_detalle,
    etiquetas, etiquetas_detalle,
    organizador
    """

    categoria = serializers.IntegerField(source="genero_id", allow_null=True, read_only=True)
    categoria_detalle = GeneroBreveSerializer(source="genero", read_only=True)
    etiquetas = serializers.PrimaryKeyRelatedField(source="tags", many=True, read_only=True)
    etiquetas_detalle = TagBreveSerializer(source="tags", many=True, read_only=True)
    organizador = serializers.CharField(source="organizador.username", read_only=True)

    class Meta:
        model = Evento
        fields = (
            "id",
            "titulo",
            "descripcion",
            "lugar",
            "categoria",
            "categoria_detalle",
            "etiquetas",
            "etiquetas_detalle",
            "organizador",
        )


# ─── Entrada ───


class EventoEscrituraSerializer(serializers.ModelSerializer):
    """Entrada de E2 (crear), E4 (PUT) y E5 (PATCH).

    - titulo, descripcion y lugar usan los validadores propios.
    - categoria acepta null (allow_null=True) y es opcional.
    - etiquetas acepta lista vacía y es opcional.
    - organizador no está en `fields`  si el cliente lo envía, DRF lo ignora.
    """

    titulo = serializers.CharField(
        validators=[validar_titulo],
        error_messages={
            "required": "Este campo es obligatorio.",
            "blank": "Este campo no puede estar vacío.",
        },
    )
    descripcion = serializers.CharField(
        validators=[validar_descripcion],
        error_messages={
            "required": "Este campo es obligatorio.",
            "blank": "Este campo no puede estar vacío.",
        },
    )
    lugar = serializers.CharField(
        validators=[validar_lugar],
        error_messages={
            "required": "Este campo es obligatorio.",
            "blank": "Este campo no puede estar vacío.",
        },
    )

    categoria = serializers.PrimaryKeyRelatedField(
        source="genero",
        queryset=Genero.objects.all(),
        allow_null=True,
        required=False,
    )
    etiquetas = serializers.PrimaryKeyRelatedField(
        source="tags",
        queryset=Tag.objects.all(),
        many=True,
        required=False,
    )

    class Meta:
        model = Evento
        fields = ("titulo", "descripcion", "lugar", "categoria", "etiquetas")

    def update(self, instance, validated_data):
        #PUT/PATCH: la lista de etiquetas REEMPLAZA a la anterior
        tags = validated_data.pop("tags", None)
        for attr, value in validated_data.items():
            setattr(instance, attr, value)
        instance.save()
        if tags is not None:
            instance.tags.set(tags)
        return instance