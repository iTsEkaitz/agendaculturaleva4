"""Serializers de autenticación.

- RegistroSerializer: crea un usuario validando password == password2.
- PerfilSerializer: devuelve id, username y email del dueño del token.
"""
from django.contrib.auth import get_user_model
from django.contrib.auth.password_validation import validate_password
from rest_framework import serializers

Usuario = get_user_model()


class RegistroSerializer(serializers.ModelSerializer):
    #POST /auth/register/ 201 con {id, username, email}.


    password = serializers.CharField(
        write_only=True,
        validators=[validate_password],
        error_messages={
            "required": "La contraseña es obligatoria.",
            "blank": "La contraseña no puede estar vacía.",
        },
    )
    password2 = serializers.CharField(
        write_only=True,
        error_messages={
            "required": "Debes repetir la contraseña.",
            "blank": "Debes repetir la contraseña.",
        },
    )

    class Meta:
        model = Usuario
        fields = ("id", "username", "email", "password", "password2")
        extra_kwargs = {
            "email": {"required": False, "allow_blank": True},
        }

    def validate(self, attrs):
        if attrs.get("password") != attrs.get("password2"):
            raise serializers.ValidationError(
                {"password2": ["Las contraseñas no coinciden."]}
            )
        return attrs

    def create(self, validated_data):
        validated_data.pop("password2", None)
        return Usuario.objects.create_user(**validated_data)


class PerfilSerializer(serializers.ModelSerializer):
    """GET /auth/profile/ → 200 con {id, username, email}. Solo lectura."""

    class Meta:
        model = Usuario
        fields = ("id", "username", "email")
        read_only_fields = fields