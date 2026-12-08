from django.db import models
from django.conf import settings

# Create your models here.

class Genero(models.Model):
    nombre = models.CharField("nombre", max_length=100, unique=True)

    class Meta:
        verbose_name = "genero"
        verbose_name_plural = "generos"
        ordering = ["nombre"]

    def __str__(self) -> str:
        return self.nombre

class Tag(models.Model):
    nombre = models.CharField("nombre", max_length=100, unique=True)

    class Meta:
        verbose_name = "tag"
        verbose_name_plural = "tags"
        ordering = ["nombre"]

    def __str__(self) -> str:
        return self.nombre

class Evento(models.Model):
    titulo = models.CharField("titulo", max_length=200)
    descripcion = models.TextField("descripcion")
    lugar = models.CharField("lugar", max_length=200)
    genero = models.ForeignKey(
        Genero,
        on_delete=models.PROTECT,
        null = True,
        blank = True,
        related_name="eventos",
        db_column="categoria_id",
    )
    tags = models.ManyToManyField(
        Tag,
        blank=True,
        related_name="eventos",
    )
    organizador = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="eventos_organizados",
    )

    class Meta:
        ordering = ["titulo"]
        verbose_name = "evento"
        verbose_name_plural = "eventos"

    def __str__(self) -> str:
        return self.titulo