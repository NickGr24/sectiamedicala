from django.contrib import admin
from .models import Patient


@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    list_display = ("nume", "prenume", "patronimicul", "grupa_academica")
    search_fields = ("nume", "prenume", "grupa_academica")
    list_filter = ("grupa_academica",)
