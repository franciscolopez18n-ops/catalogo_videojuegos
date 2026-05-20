from django.urls import reverse_lazy
from django.views.generic import CreateView
from .forms import RegistroFormulario # Importa la clase

# Crea una vista para crear usuarios
class RegistroUsuario(CreateView):
    form_class = RegistroFormulario # Usa el formulario personalizado para registrar usuarios
    template_name = 'registration/signup.html' # Muestra esta pagina 
    success_url = reverse_lazy('login') # Django busca la URL donde name='login'