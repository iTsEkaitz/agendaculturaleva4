from rest_framework import serializers


def validar_nombre_genero(valor: str) -> str:
    valor = (valor or "").strip()
    if len(valor) < 1:
        raise serializers.ValidationError(["El nombre no puede estar vacío."])
    if len(valor) > 100:
        raise serializers.ValidationError(["El nombre no puede superar los 100 caracteres."])
    return valor