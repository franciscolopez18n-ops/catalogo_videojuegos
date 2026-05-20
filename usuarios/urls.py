from django.urls import path
from .views import RegistroUsuario 

urlpatterns = [
    path(
        'registro/', # nombre
        RegistroUsuario.as_view(), # vista
        name='signup' # clave
    ),
]