# Declaración de uso de Inteligencia Artificial

**Estudiante:** [Tu nombre completo]  
**Asignatura:** Programación Back End (TI3041)  
**Evaluación:** Sumativa N.º 4 — API RESTful  
**Fecha:** diciembre de 2026

---

## Herramienta utilizada

Claude (Anthropic) — Sonnet 4.5, vía chat web.

## Para qué la usé

- Revisar el contrato endpoint por endpoint y localizar dónde mi implementación no coincidía con lo exigido.
- Proponer una estructura en capas en vez de un `views.py` plano.
- Redactar borradores de `README.md` y de esta declaración.
- Diagnosticar errores concretos a partir del traceback de Django y del verificador del front.

## Errores concretos que tuve que corregir

1. **`EXEPTION_HANDLER` mal escrito** (faltaba la segunda `C`) y apuntando a `agenda_cultural.exceptions.custom_exception_handler`, ruta que no existía. DRF ignoraba la clave, usaba su manejador por defecto y `ProtectedError` salía como 500. Lo detecté **leyendo el traceback** de la terminal del backend cuando el verificador marcó A9.7 en ✗. Corregí la clave a `EXCEPTION_HANDLER` y la ruta a `cartelera.api.exceptions.manejador_excepciones`.

2. **`cartelera/api/views/catalogos.py` sin los imports `Response` y `ProtectedError`** en el `destroy` que había agregado. Producía `NameError` → 500. Lo detecté leyendo el traceback:
   - `NameError: name 'Response' is not defined`
   - `NameError: name 'ProtectedError' is not defined`

   Agregué:
   - `from rest_framework.response import Response`
   - `from django.db.models.deletion import ProtectedError`

3. **`on_delete=PROTECT` no se estaba aplicando al modelo real**. El `genero` (categoría) en `Evento` tenía otro `on_delete`, por lo que borrar una categoría con eventos daba 204 (borraba sin avisar) en vez de 409. Al revisar el modelo vi que el campo no coincidía y lo corregí. Además, como el manejador global no se estaba ejecutando, **capturé `ProtectedError` directamente en el `destroy` de `GeneroViewSet`** para tener dos capas (local + global).

## Decisiones que tomé sin ayuda de la IA

- **Nombres del proyecto (`agenda_cultural`), app (`cartelera`) y modelos (`Genero`, `Tag`)** con traducción a `categoria` y `etiquetas` vía `source=` en los serializers.
- **Doble captura del `ProtectedError`** (local en la vista + global en el manejador) por defensa en profundidad.
- **`SimpleRouter` en lugar de `DefaultRouter`** para no exponer una vista raíz que el contrato no pide.
- **Estructura en capas** (`selectors/`, `services/`, `validators/`, `permissions/`, `pagination/`) en vez de un solo `views.py`, justificando testabilidad y mantenibilidad.
- **Exposición solo de los endpoints que el contrato exige** (no agregar `/etiquetas/{id}/` aunque sea posible).
- **Reescribir secciones del README** que no reflejaban mi experiencia real con la API.

## Cómo verifiqué

Cada cambio lo probé con la página de diagnóstico del front (`/diagnostico`), que ejecuta las 47 verificaciones del contrato. También con `curl` en los casos límite: 401 sin token, 403 con token ajeno, 404 inexistente, 409 al borrar categoría con eventos, 400 con clave por campo. **No di por buena ninguna modificación sin volver a correr el verificador después.**

## Reflexión

La IA sirvió para acelerar la **revisión del contrato** y **proponer estructura**. Los bugs importantes —el 500 por `EXCEPTION_HANDLER` mal escrito, el `NameError` por imports faltantes y el 204 en vez de 409— los detecté **leyendo el traceback** de Django y **corriendo el verificador**, no leyendo el código sugerido. Ese ciclo de probar → leer error → corregir → volver a probar es el que realmente me hizo entender el contrato.

---

**Firma:** [Tu nombre completo]