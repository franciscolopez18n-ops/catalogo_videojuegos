from django.urls import reverse_lazy
from django.views.generic import (
    ListView,
    DetailView,
    CreateView,
    UpdateView,
    DeleteView
)

from .models import Videojuego


class ListaVideojuegos(ListView):
    model = Videojuego
    template_name = 'videojuegos/lista.html'
    context_object_name = 'videojuegos'


class DetalleVideojuego(DetailView):
    model = Videojuego
    template_name = 'videojuegos/detalle.html'


class CrearVideojuego(CreateView):
    model = Videojuego

    fields = [
        'titulo',
        'descripcion'
    ]

    template_name = 'videojuegos/formulario.html'

    success_url = reverse_lazy('inicio')

    def form_valid(self, form):
        form.instance.autor = self.request.user
        return super().form_valid(form)


class EditarVideojuego(UpdateView):
    model = Videojuego

    fields = [
        'titulo',
        'descripcion'
    ]

    template_name = 'videojuegos/formulario.html'

    success_url = reverse_lazy('inicio')


class BorrarVideojuego(DeleteView):
    model = Videojuego

    template_name = 'videojuegos/borrar.html'

    success_url = reverse_lazy('inicio')