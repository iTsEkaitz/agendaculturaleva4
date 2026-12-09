from rest_framework import serializers


def validar_nombre_tag(valor: str) -> str:
    valor = (valor or "").strip()
    if len(valor) < 1:
        raise serializers.ValidationError(["El nombre no puede estar vacío."])
    if len(valor) > 50:
        raise serializers.ValidationError(["El nombre no puede superar los 50 caracteres."])
    return valor