from django.urls import path
from . import views

urlpatterns = [
    path('', views.ListaVideojuegos.as_view(), name='inicio'),

    path(
        'videojuego/<int:pk>/', # Indicamos que la PK es un numero entero
        views.DetalleVideojuego.as_view(),
        name='detalle_videojuego'
    ),

    path(
        'crear/',
        views.CrearVideojuego.as_view(),
        name='crear_videojuego'
    ),

    path(
        'editar/<int:pk>/',
        views.EditarVideojuego.as_view(),
        name='editar_videojuego'
    ),

    path(
        'borrar/<int:pk>/',
        views.BorrarVideojuego.as_view(),
        name='borrar_videojuego'
    ),
]