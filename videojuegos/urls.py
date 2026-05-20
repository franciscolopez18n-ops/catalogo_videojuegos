from django.urls import path
from . import views

# Cada URL (el name es la 'clave') llama a una Vista
urlpatterns = [
    # La pagina de inicio se muestra al entrar a http://127.0.0.1:8000/
    path(
        '', 
        views.ListaVideojuegos.as_view(), 
        name='inicio' # Clave
    ),

    # Muestra los detalles
    path(
        'videojuego/<int:pk>/', # nombre
        views.DetalleVideojuego.as_view(), # Vista
        name='detalle_videojuego' # Clave
        # Evita que pongamos cosas como <a href="/videojuego/5/">, PONEMOS: href="{% url 'detalle_videojuego' videojuego.pk %}"
    ),

    # Para añadir un juego
    path(
        'crear/', # Nombre de la URL
        views.CrearVideojuego.as_view(), # Vista
        name='crear_videojuego' # La clave
    ),

    # Para editar un juego
    path(
        'editar/<int:pk>/',
        views.EditarVideojuego.as_view(),
        name='editar_videojuego'
    ),

    # Para borrar un juego
    path(
        'borrar/<int:pk>/',
        views.BorrarVideojuego.as_view(),
        name='borrar_videojuego'
    ),
]