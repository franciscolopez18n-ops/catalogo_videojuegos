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
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.contrib import messages

# Agregamos nuevas funcionalidades de busqueda
class ListaVideojuegos(ListView):
    model = Videojuego
    template_name = 'videojuegos/lista.html'
    context_object_name = 'videojuegos'

    def get_queryset(self):
        queryset = Videojuego.objects.all()

        busqueda = self.request.GET.get("buscar")

        if busqueda:
            queryset = queryset.filter(
                titulo__icontains=busqueda
            )

        return queryset



class DetalleVideojuego(DetailView):
    model = Videojuego
    template_name = 'videojuegos/detalle.html'


class CrearVideojuego(LoginRequiredMixin, CreateView):
    model = Videojuego

    fields = [
        'titulo',
        'descripcion',
        'imagen' # Añadimos la imagen
    ]

    template_name = 'videojuegos/formulario.html'

    success_url = reverse_lazy('inicio')

    def form_valid(self, form):
        form.instance.autor = self.request.user
        return super().form_valid(form)


class EditarVideojuego(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    model = Videojuego

    fields = [
        'titulo',
        'descripcion',
        'imagen' # Añadimos la imagen
    ]

    template_name = 'videojuegos/formulario.html'

    success_url = reverse_lazy('inicio')
    

    def test_func(self):
        videojuego = self.get_object()

        return (
            self.request.user == videojuego.autor
            or self.request.user.is_staff
            or self.request.user.is_superuser
        )

    def handle_no_permission(self):
        messages.error(
            self.request,
            "No tienes permisos para editar este videojuego"
        )

        return redirect('inicio')

class BorrarVideojuego(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    model = Videojuego # Trabaja con el modelo Videojuego

    template_name = 'videojuegos/borrar.html'

    success_url = reverse_lazy('inicio')
    
    def test_func(self):
        videojuego = self.get_object()

        return (
            self.request.user == videojuego.autor
            or self.request.user.is_staff
            or self.request.user.is_superuser
        )

    def handle_no_permission(self):
        messages.error(
            self.request,
            "No tienes permisos para borrar este videojuego"
        )

        return redirect('inicio')