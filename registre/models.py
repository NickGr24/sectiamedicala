from django.db import models
from patients.models import Patient


class RegistruBolnavi(models.Model):
    patient = models.ForeignKey(
        Patient,
        on_delete=models.PROTECT,
        verbose_name="Pacient",
        related_name="inregistrari_bolnavi",
    )
    nume = models.CharField("Nume", max_length=100)
    prenume = models.CharField("Prenume", max_length=100)
    patronimicul = models.CharField("Patronimicul", max_length=100, blank=True, default="")
    grupa_academica = models.CharField("Grupa academică", max_length=50, blank=True, default="")
    adresare = models.PositiveIntegerField("Adresare", null=True, blank=True)
    diagnosticul = models.TextField("Diagnosticul")
    indicatii = models.TextField("Indicații", blank=True, default="")
    created_at = models.DateTimeField("Data înregistrării", auto_now_add=True)
    updated_at = models.DateTimeField("Ultima modificare", auto_now=True)

    class Meta:
        verbose_name = "Înregistrare bolnav"
        verbose_name_plural = "Registru bolnavi"
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.nume} {self.prenume} — {self.diagnosticul[:40]}"


class RegistruCertificate(models.Model):
    patient = models.ForeignKey(
        Patient,
        on_delete=models.PROTECT,
        verbose_name="Pacient",
        related_name="inregistrari_certificate",
    )
    nume = models.CharField("Nume", max_length=100)
    prenume = models.CharField("Prenume", max_length=100)
    patronimicul = models.CharField("Patronimicul", max_length=100, blank=True, default="")
    grupa_academica = models.CharField("Grupa academică", max_length=50, blank=True, default="")
    adresare = models.PositiveIntegerField("Adresare", null=True, blank=True)
    diagnosticul = models.TextField("Diagnosticul")
    data_inceput = models.DateField("Data început")
    data_sfarsit = models.DateField("Data sfârșit")
    numar_zile = models.PositiveIntegerField("Număr de zile", editable=False, default=0)
    created_at = models.DateTimeField("Data înregistrării", auto_now_add=True)
    updated_at = models.DateTimeField("Ultima modificare", auto_now=True)

    class Meta:
        verbose_name = "Certificat medical"
        verbose_name_plural = "Registru certificate"
        ordering = ["-created_at"]

    def save(self, *args, **kwargs):
        if self.data_inceput and self.data_sfarsit:
            delta = self.data_sfarsit - self.data_inceput
            self.numar_zile = max(delta.days, 0)
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.nume} {self.prenume} — {self.data_inceput} - {self.data_sfarsit}"
