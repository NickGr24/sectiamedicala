from django.urls import path
from . import views
from . import export

urlpatterns = [
    # Register 1: Bolnavi
    path("bolnavi/", views.BolnaviListView.as_view(), name="bolnavi-list"),
    path("bolnavi/adauga/", views.BolnaviCreateView.as_view(), name="bolnavi-create"),
    path("bolnavi/<int:pk>/editeaza/", views.BolnaviUpdateView.as_view(), name="bolnavi-update"),
    path("bolnavi/<int:pk>/sterge/", views.BolnaviDeleteView.as_view(), name="bolnavi-delete"),
    path("bolnavi/export/excel/", export.bolnavi_export_excel, name="bolnavi-export-excel"),
    path("bolnavi/export/pdf/", export.bolnavi_export_pdf, name="bolnavi-export-pdf"),

    # Register 2: Certificate
    path("certificate/", views.CertificateListView.as_view(), name="certificate-list"),
    path("certificate/adauga/", views.CertificateCreateView.as_view(), name="certificate-create"),
    path("certificate/<int:pk>/editeaza/", views.CertificateUpdateView.as_view(), name="certificate-update"),
    path("certificate/<int:pk>/sterge/", views.CertificateDeleteView.as_view(), name="certificate-delete"),
    path("certificate/export/excel/", export.certificate_export_excel, name="certificate-export-excel"),
    path("certificate/export/pdf/", export.certificate_export_pdf, name="certificate-export-pdf"),
]
