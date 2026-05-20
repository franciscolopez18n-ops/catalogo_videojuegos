from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

# Creamos un formulario personalizado 
class RegistroFormulario(UserCreationForm):

    class Meta:
        model = User

        fields = [
            'username',
            'email',
            'password1',
            'password2'
        ]