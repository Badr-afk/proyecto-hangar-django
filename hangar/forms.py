from django import forms
from .models import Avion

class AvionForm(forms.ModelForm):
    class Meta:
        model = Avion
        fields = ['matricula', 'modelo', 'fecha_fabricacion', 'en_vuelo']
        widgets = {
            'matricula': forms.TextInput(attrs={'class': 'form-control'}),
            'modelo': forms.TextInput(attrs={'class': 'form-control'}),
            'fecha_fabricacion': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'en_vuelo': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }