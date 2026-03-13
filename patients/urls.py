from django.urls import path
from . import views

urlpatterns = [
    path("autocomplete/", views.patient_autocomplete, name="patient-autocomplete"),
]
