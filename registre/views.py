from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.decorators import login_required
from django.urls import reverse_lazy
from django.contrib import messages
from django.db.models import Q

from .models import RegistruBolnavi, RegistruCertificate
from .forms import RegistruBolnaviForm, RegistruCertificateForm
from .choices import INDICATII_PREDEFINITE


# ── Register 1: Bolnavi ──────────────────────────────────────────────

class BolnaviListView(LoginRequiredMixin, ListView):
    model = RegistruBolnavi
    template_name = "registre/registru_bolnavi_list.html"
    context_object_name = "entries"
    paginate_by = 25

    def get_queryset(self):
        qs = super().get_queryset()
        search = self.request.GET.get("search", "").strip()
        if search:
            qs = qs.filter(
                Q(nume__icontains=search) |
                Q(prenume__icontains=search) |
                Q(diagnosticul__icontains=search) |
                Q(grupa_academica__icontains=search)
            )
        return qs

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx["search"] = self.request.GET.get("search", "")
        ctx["page_title"] = "Registrul de evidență a bolnavilor la domiciliu și tratament staționar"
        return ctx


class BolnaviCreateView(LoginRequiredMixin, CreateView):
    model = RegistruBolnavi
    form_class = RegistruBolnaviForm
    template_name = "registre/registru_bolnavi_form.html"
    success_url = reverse_lazy("bolnavi-list")

    def form_valid(self, form):
        messages.success(self.request, "Înregistrarea a fost adăugată cu succes.")
        return super().form_valid(form)

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx["indicatii_predefinite"] = INDICATII_PREDEFINITE
        ctx["page_title"] = "Adaugă înregistrare"
        ctx["is_edit"] = False
        return ctx


class BolnaviUpdateView(LoginRequiredMixin, UpdateView):
    model = RegistruBolnavi
    form_class = RegistruBolnaviForm
    template_name = "registre/registru_bolnavi_form.html"
    success_url = reverse_lazy("bolnavi-list")

    def get_initial(self):
        return {"patient_id": self.object.patient_id}

    def form_valid(self, form):
        messages.success(self.request, "Înregistrarea a fost actualizată.")
        return super().form_valid(form)

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx["indicatii_predefinite"] = INDICATII_PREDEFINITE
        ctx["page_title"] = "Editează înregistrare"
        ctx["is_edit"] = True
        return ctx


class BolnaviDeleteView(LoginRequiredMixin, DeleteView):
    model = RegistruBolnavi
    success_url = reverse_lazy("bolnavi-list")
    template_name = "registre/confirm_delete.html"

    def form_valid(self, form):
        messages.success(self.request, "Înregistrarea a fost ștearsă.")
        return super().form_valid(form)

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx["cancel_url"] = reverse_lazy("bolnavi-list")
        return ctx


# ── Register 2: Certificate ──────────────────────────────────────────

class CertificateListView(LoginRequiredMixin, ListView):
    model = RegistruCertificate
    template_name = "registre/registru_certificate_list.html"
    context_object_name = "entries"
    paginate_by = 25

    def get_queryset(self):
        qs = super().get_queryset()
        search = self.request.GET.get("search", "").strip()
        if search:
            qs = qs.filter(
                Q(nume__icontains=search) |
                Q(prenume__icontains=search) |
                Q(diagnosticul__icontains=search) |
                Q(grupa_academica__icontains=search)
            )
        return qs

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx["search"] = self.request.GET.get("search", "")
        ctx["page_title"] = "Registrul de Evidența a Certificatelor medicale"
        return ctx


class CertificateCreateView(LoginRequiredMixin, CreateView):
    model = RegistruCertificate
    form_class = RegistruCertificateForm
    template_name = "registre/registru_certificate_form.html"
    success_url = reverse_lazy("certificate-list")

    def form_valid(self, form):
        messages.success(self.request, "Certificatul a fost adăugat cu succes.")
        return super().form_valid(form)

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx["page_title"] = "Adaugă certificat medical"
        ctx["is_edit"] = False
        return ctx


class CertificateUpdateView(LoginRequiredMixin, UpdateView):
    model = RegistruCertificate
    form_class = RegistruCertificateForm
    template_name = "registre/registru_certificate_form.html"
    success_url = reverse_lazy("certificate-list")

    def get_initial(self):
        return {"patient_id": self.object.patient_id}

    def form_valid(self, form):
        messages.success(self.request, "Certificatul a fost actualizat.")
        return super().form_valid(form)

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx["page_title"] = "Editează certificat medical"
        ctx["is_edit"] = True
        return ctx


class CertificateDeleteView(LoginRequiredMixin, DeleteView):
    model = RegistruCertificate
    success_url = reverse_lazy("certificate-list")
    template_name = "registre/confirm_delete.html"

    def form_valid(self, form):
        messages.success(self.request, "Certificatul a fost șters.")
        return super().form_valid(form)

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx["cancel_url"] = reverse_lazy("certificate-list")
        return ctx
