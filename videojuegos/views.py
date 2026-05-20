# Importamos
from django.urls import reverse_lazy
from django.shortcuts import redirect # Para redirigir en caso de error
from django.views.generic import (
    ListView,
    DetailView,
    CreateView,
    UpdateView,
    DeleteView
)
from .models import Videojuego
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin # Para que tengas que estar logueado
from django.contrib import messages

# Agregamos nuevas funcionalidades de busqueda
class ListaVideojuegos(ListView):
    model = Videojuego # Toma como modelo la clase Videojuego de 'models.py'
    template_name = 'videojuegos/lista.html'
    context_object_name = 'videojuegos'

    def get_queryset(self):
        videojuegos  = Videojuego.objects.all() # Sacamos todos los juegos

        busqueda = self.request.GET.get("buscar") # Obtenemos el valor de la URL (la cadena)

        # Obtenemos el valor de la busqueda (GET) [FUNCION ADICIONAL DE BUSQUEDA]
        if busqueda:
            # Aqui solo dejamos los juegos que contengan lo que estamos filtrando
            videojuegos  = videojuegos .filter(
                titulo__icontains=busqueda 
            )

        return videojuegos 


# Muestra los detalles
class DetalleVideojuego(DetailView):
    model = Videojuego # Modelo
    template_name = 'videojuegos/detalle.html' # Muestra este html

# Crea vistas de videojuegos si estas logueado
class CrearVideojuego(LoginRequiredMixin, CreateView):
    model = Videojuego

    fields = [
        'titulo',
        'descripcion',
        'imagen' # Añadimos la imagen
    ]

    template_name = 'videojuegos/formulario.html' # Muestra este archivo
    success_url = reverse_lazy('inicio') # Redirige a urls.py donde "name='inicio' "

    # Si el formulario es valido
    def form_valid(self, form):
        form.instance.autor = self.request.user # El autor sera el usuario logueado
        return super().form_valid(form)

# Editar vistas de videojuegos si estas logueado Y SI EL RETURN ES TRUE
class EditarVideojuego(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    model = Videojuego

    fields = [
        'titulo',
        'descripcion',
        'imagen' # Añadimos la imagen
    ]

    template_name = 'videojuegos/formulario.html'
    success_url = reverse_lazy('inicio')
    
    # Comprobamos si tiene permisos para editar
    def test_func(self):
        videojuego = self.get_object() # Obtenemos el videojuego

        # Comprobamos, gracias a "UserPassesTestMixin" en caso de que sea False bloquea al usuario
        return (
            self.request.user == videojuego.autor # ¿Es el autor?
            or self.request.user.is_staff # ¿Es admin?
            or self.request.user.is_superuser # ¿Es el super usuario?
        )
    
    # Si no tiene permiso
    def handle_no_permission(self):
        messages.error(
            self.request,
            "No tienes permisos para editar este videojuego"
        )

        return redirect('inicio')

# Borrar vistas de videojuegos si estas logueado Y SI EL RETURN ES TRUE
class BorrarVideojuego(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    model = Videojuego # Trabaja con el modelo Videojuego
    template_name = 'videojuegos/borrar.html'
    success_url = reverse_lazy('inicio')
    
    def test_func(self):
        videojuego = self.get_object()

        # Si es True se borra
        return (
            self.request.user == videojuego.autor # ¿Es el autor?
            or self.request.user.is_staff # ¿Es admin?
            or self.request.user.is_superuser # ¿Es el super usuario?
        )

    def handle_no_permission(self):
        messages.error(
            self.request,
            "No tienes permisos para borrar este videojuego"
        )

        return redirect('inicio')