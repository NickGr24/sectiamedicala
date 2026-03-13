from django import forms
from patients.models import Patient
from .models import RegistruBolnavi, RegistruCertificate


class RegistruBolnaviForm(forms.ModelForm):
    patient_id = forms.IntegerField(widget=forms.HiddenInput(), required=False)

    class Meta:
        model = RegistruBolnavi
        fields = [
            "nume", "prenume", "patronimicul",
            "grupa_academica", "adresare",
            "diagnosticul", "indicatii",
        ]
        widgets = {
            "nume": forms.TextInput(attrs={
                "class": "form-control",
                "autocomplete": "off",
                "placeholder": "Introduceți numele...",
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
            "adresare": forms.NumberInput(attrs={
                "class": "form-control",
                "min": "0",
            }),
            "diagnosticul": forms.Textarea(attrs={
                "class": "form-control",
                "rows": 2,
            }),
            "indicatii": forms.Textarea(attrs={
                "class": "form-control",
                "rows": 2,
                "id": "id_indicatii",
            }),
        }

    def clean(self):
        cleaned_data = super().clean()
        patient_id = cleaned_data.get("patient_id")
        if patient_id:
            try:
                cleaned_data["patient_obj"] = Patient.objects.get(pk=patient_id)
            except Patient.DoesNotExist:
                raise forms.ValidationError("Pacientul selectat nu a fost găsit.")
        else:
            # Create new patient from form data
            nume = cleaned_data.get("nume", "").strip()
            prenume = cleaned_data.get("prenume", "").strip()
            if not nume or not prenume:
                raise forms.ValidationError("Numele și prenumele sunt obligatorii.")
            patient, _ = Patient.objects.get_or_create(
                nume=nume,
                prenume=prenume,
                defaults={
                    "patronimicul": cleaned_data.get("patronimicul", ""),
                    "grupa_academica": cleaned_data.get("grupa_academica", ""),
                },
            )
            cleaned_data["patient_obj"] = patient
        return cleaned_data

    def save(self, commit=True):
        instance = super().save(commit=False)
        instance.patient = self.cleaned_data["patient_obj"]
        if commit:
            instance.save()
        return instance


class RegistruCertificateForm(forms.ModelForm):
    patient_id = forms.IntegerField(widget=forms.HiddenInput(), required=False)

    class Meta:
        model = RegistruCertificate
        fields = [
            "nume", "prenume", "patronimicul",
            "grupa_academica", "adresare",
            "diagnosticul",
            "data_inceput", "data_sfarsit",
        ]
        widgets = {
            "nume": forms.TextInput(attrs={
                "class": "form-control",
                "autocomplete": "off",
                "placeholder": "Introduceți numele...",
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
            "adresare": forms.NumberInput(attrs={
                "class": "form-control",
                "min": "0",
            }),
            "diagnosticul": forms.Textarea(attrs={
                "class": "form-control",
                "rows": 2,
            }),
            "data_inceput": forms.DateInput(attrs={
                "class": "form-control",
                "type": "date",
            }),
            "data_sfarsit": forms.DateInput(attrs={
                "class": "form-control",
                "type": "date",
            }),
        }

    def clean(self):
        cleaned_data = super().clean()
        start = cleaned_data.get("data_inceput")
        end = cleaned_data.get("data_sfarsit")
        if start and end and end < start:
            raise forms.ValidationError(
                "Data sfârșit nu poate fi anterioară datei de început."
            )
        patient_id = cleaned_data.get("patient_id")
        if patient_id:
            try:
                cleaned_data["patient_obj"] = Patient.objects.get(pk=patient_id)
            except Patient.DoesNotExist:
                raise forms.ValidationError("Pacientul selectat nu a fost găsit.")
        else:
            nume = cleaned_data.get("nume", "").strip()
            prenume = cleaned_data.get("prenume", "").strip()
            if not nume or not prenume:
                raise forms.ValidationError("Numele și prenumele sunt obligatorii.")
            patient, _ = Patient.objects.get_or_create(
                nume=nume,
                prenume=prenume,
                defaults={
                    "patronimicul": cleaned_data.get("patronimicul", ""),
                    "grupa_academica": cleaned_data.get("grupa_academica", ""),
                },
            )
            cleaned_data["patient_obj"] = patient
        return cleaned_data

    def save(self, commit=True):
        instance = super().save(commit=False)
        instance.patient = self.cleaned_data["patient_obj"]
        if commit:
            instance.save()
        return instance
