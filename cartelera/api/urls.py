#Rutas de la API
from django.urls import include, path
from rest_framework.routers import SimpleRouter
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

from cartelera.api.api import (
    EventoViewSet,
    GeneroViewSet,
    PerfilView,
    RegistroView,
    TagViewSet,
)

router = SimpleRouter()
router.register(r"categorias", GeneroViewSet, basename="categoria")
router.register(r"etiquetas", TagViewSet, basename="etiqueta")
router.register(r"eventos", EventoViewSet, basename="evento")

urlpatterns = [
    path("auth/register/", RegistroView.as_view(), name="register"),
    path("auth/profile/", PerfilView.as_view(), name="profile"),
    path("auth/token/", TokenObtainPairView.as_view(), name="token_obtain_pair"),
    path("auth/token/refresh/", TokenRefreshView.as_view(), name="token_refresh"),
    path("", include(router.urls)),
]