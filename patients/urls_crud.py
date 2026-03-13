from django.urls import path
from . import views_crud

urlpatterns = [
    path("", views_crud.PatientListView.as_view(), name="patient-list"),
    path("adauga/", views_crud.PatientCreateView.as_view(), name="patient-create"),
    path("<int:pk>/editeaza/", views_crud.PatientUpdateView.as_view(), name="patient-update"),
    path("<int:pk>/sterge/", views_crud.PatientDeleteView.as_view(), name="patient-delete"),
]
