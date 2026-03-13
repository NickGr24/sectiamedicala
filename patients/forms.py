from django import forms
from .models import Patient


class PatientForm(forms.ModelForm):
    class Meta:
        model = Patient
        fields = ["nume", "prenume", "patronimicul", "grupa_academica"]
        widgets = {
            "nume": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Nume",
            }),
            "prenume": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Prenume",
            }),
            "patronimicul": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Patronimicul",
            }),
            "grupa_academica": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "ex: MIA-2301",
            }),
        }
