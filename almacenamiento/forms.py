from django import forms

from .models import Contenedor


class ContenedorForm(forms.ModelForm):
    class Meta:
        model = Contenedor
        fields = ['nombre', 'categoria', 'cantidad', 'fecha']
        widgets = {
            'fecha': forms.DateInput(
                format='%Y-%m-%d',
                attrs={'type': 'date'},
            ),
        }
