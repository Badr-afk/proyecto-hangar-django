from django import forms
from django.contrib.auth.forms import UserCreationForm 
from django.contrib.auth.models import User
from .models import Avion


class AvionForm(forms.ModelForm):
    class Meta:
        model = Avion
        fields = ["matricula", "modelo", "fecha_fabricacion", "en_vuelo"]
        widgets = {
            "matricula": forms.TextInput(attrs={"class": "form-control"}),
            "modelo": forms.TextInput(attrs={"class": "form-control"}),
            "fecha_fabricacion": forms.DateInput(
                attrs={"class": "form-control", "type": "date"}
            ),
            "en_vuelo": forms.CheckboxInput(attrs={"class": "form-check-input"}),
        }


class RegistroUsuarioForm(UserCreationForm):
    email = forms.EmailField(
        required=True, widget=forms.EmailInput(attrs={"class": "form-control"})
    )

    class Meta:
        model = User
        fields = ["username", "email"]  

    def __init__(self, *args, **kwargs):
        super(RegistroUsuarioForm, self).__init__(*args, **kwargs)
        for field in self.fields:
            self.fields[field].widget.attrs["class"] = "form-control"
