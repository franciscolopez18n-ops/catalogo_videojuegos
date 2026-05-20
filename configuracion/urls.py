"""
URL configuration for configuracion project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
# ESTO ES LO PRIMERO QUE Django mira
from django.contrib import admin
from django.urls import path, include

# PARA LAS IMÁGENES
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    # Panel de admin para poder entrar a "http://127.0.0.1:8000/admin"
    path('admin/', admin.site.urls),

    # La raíz (/) se envía a la app videojuegos
    path('', include('videojuegos.urls')),
    
    # App de usuarios (registro, perfil, etc.)
    path('usuarios/', include('usuarios.urls')),

    # Sistema de autenticación de Django (LOGIN, LOGOUT, etc.)
    path('cuenta/', include('django.contrib.auth.urls')),
]

# Permite archivos multimedia en modo DEBUG (imagenes, etc.)
if settings.DEBUG:
    urlpatterns += static(
                        settings.MEDIA_URL, 
                        document_root=settings.MEDIA_ROOT
                    )