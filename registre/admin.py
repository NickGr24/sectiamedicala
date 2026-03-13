from django.contrib import admin
from .models import RegistruBolnavi, RegistruCertificate


@admin.register(RegistruBolnavi)
class RegistruBolnaviAdmin(admin.ModelAdmin):
    list_display = ("nume", "prenume", "grupa_academica", "diagnosticul", "created_at")
    search_fields = ("nume", "prenume", "diagnosticul")
    list_filter = ("created_at",)


@admin.register(RegistruCertificate)
class RegistruCertificateAdmin(admin.ModelAdmin):
    list_display = ("nume", "prenume", "grupa_academica", "diagnosticul",
                    "data_inceput", "data_sfarsit", "numar_zile", "created_at")
    search_fields = ("nume", "prenume", "diagnosticul")
    list_filter = ("created_at",)
