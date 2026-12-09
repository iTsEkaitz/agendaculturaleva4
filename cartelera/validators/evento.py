from rest_framework import serializers


def validar_titulo(valor: str) -> str:
    valor = (valor or "").strip()
    if len(valor) < 3:
        raise serializers.ValidationError(["El título debe tener al menos 3 caracteres."])
    if len(valor) > 200:
        raise serializers.ValidationError(["El título no puede superar los 200 caracteres."])
    return valor


def validar_descripcion(valor: str) -> str:
    valor = (valor or "").strip()
    if len(valor) < 10:
        raise serializers.ValidationError(["La descripción debe tener al menos 10 caracteres."])
    return valor


def validar_lugar(valor: str) -> str:
    valor = (valor or "").strip()
    if len(valor) < 1:
        raise serializers.ValidationError(["El lugar no puede estar vacío."])
    if len(valor) > 150:
        raise serializers.ValidationError(["El lugar no puede superar los 150 caracteres."])
    return valor