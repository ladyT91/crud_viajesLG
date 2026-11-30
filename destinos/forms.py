from django import forms
from .models import Destino
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

class DestinoForm(forms.ModelForm):
    class Meta:
        model = Destino
        fields = ['nombre', 'apellidos', 'fecha_nac']

class RegistroForm(UserCreationForm):
    email = forms.EmailField(required=True)
    class Meta:
        model = User
        fields = ["username", "email", "password1", "password2"]