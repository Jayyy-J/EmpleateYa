from django import forms
from .models import User, Vacante

# Formulario para el registro de nuevos empleadores.
class EmployerRegistrationForm(forms.ModelForm):
    # Campo de contraseña con widget para ocultar el texto.
    password = forms.CharField(widget=forms.PasswordInput)

    class Meta:
        model = User
        # Campos que se mostrarán en el formulario.
        fields = ['username', 'email', 'password']

# Formulario para la creación de nuevas vacantes.
class VacancyForm(forms.ModelForm):
    class Meta:
        model = Vacante
        # Campos que se incluirán en el formulario de creación de vacantes.
        fields = ['titulo', 'descripcion', 'salario', 'ubicacion']
