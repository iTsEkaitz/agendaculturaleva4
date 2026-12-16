# Agenda Cultural API · BACKEND · Evaluación Sumativa N.º 4

API RESTful desarrollada con **Django REST Framework** para la aplicación web
*Agenda de Eventos* (Next.js). Cumple el contrato de la Evaluación Sumativa N.º 4
de **Programación Back End (TI3041)**.

> **Nota de alcance:** este README documenta **solo el backend**
> (`agenda-cultural-api/`). El **frontend** (`frontend-eventos/`) es un proyecto
> **separado**, se entrega ya desarrollado y **no debe modificarse**; tiene su
> propio `README.md` con sus instrucciones de ejecución. Los dos se ejecutan
> **independientemente** (dos servidores, dos terminales) y se conectan por HTTP
> bajo la URL base `http://127.0.0.1:8000/api/v1`.

---

## 1. Requisitos

- Python **3.11** o superior
- Node.js **20** o superior (solo para levantar el front)
- Git (opcional)

---

## 2. Instalación del backend

```bash
cd agenda-cultural-api

# Entorno virtual
python -m venv .venv
# Windows
.venv\Scripts\Activate.ps1
# macOS / Linux
source .venv/bin/activate

# Dependencias
pip install -r requirements.txt

# Migraciones
python manage.py migrate

# Superusuario (opcional, para el admin)
python manage.py createsuperuser

# Levantar el servidor
python manage.py runserver

# levantar el front End
npm run dev