from django.urls import reverse_lazy
from django.views.generic import CreateView

from .forms import RegistroFormulario


class RegistroUsuario(CreateView):

    form_class = RegistroFormulario

    template_name = 'registration/signup.html'

    success_url = reverse_lazy('login')