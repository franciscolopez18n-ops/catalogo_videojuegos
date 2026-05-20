from django.db import models
from django.contrib.auth.models import User

# Creamos el modelo de las vistas
class Videojuego(models.Model):
    titulo = models.CharField(max_length=200)
    descripcion = models.TextField()
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    autor = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    # Añadimos imagenes
    imagen = models.ImageField(
                upload_to='videojuegos/', 
                null=True, blank=True
            )

    def __str__(self):
        return self.titulo