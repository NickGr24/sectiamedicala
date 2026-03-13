from django.db import models


class Patient(models.Model):
    nume = models.CharField("Nume", max_length=100, db_index=True)
    prenume = models.CharField("Prenume", max_length=100, db_index=True)
    patronimicul = models.CharField("Patronimicul", max_length=100, blank=True, default="")
    grupa_academica = models.CharField("Grupa academică", max_length=50, blank=True, default="")

    class Meta:
        verbose_name = "Pacient"
        verbose_name_plural = "Pacienți"
        ordering = ["nume", "prenume"]
        indexes = [
            models.Index(fields=["nume", "prenume"], name="idx_patient_name"),
        ]

    def __str__(self):
        parts = [self.nume, self.prenume]
        if self.patronimicul:
            parts.append(self.patronimicul)
        return " ".join(parts)
