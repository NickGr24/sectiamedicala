import io
from django.http import HttpResponse
from django.contrib.auth.decorators import login_required
from django.template.loader import render_to_string
from django.db.models import Q
from openpyxl import Workbook
from openpyxl.styles import Font, Alignment, PatternFill, Border, Side
from weasyprint import HTML

from .models import RegistruBolnavi, RegistruCertificate


def _filter_qs(qs, search):
    if search:
        qs = qs.filter(
            Q(nume__icontains=search) |
            Q(prenume__icontains=search) |
            Q(diagnosticul__icontains=search) |
            Q(grupa_academica__icontains=search)
        )
    return qs


def _style_header(ws, headers):
    header_font = Font(bold=True, size=10, color="FFFFFF")
    header_fill = PatternFill(start_color="0D6EFD", end_color="0D6EFD", fill_type="solid")
    thin_border = Border(
        left=Side(style="thin"),
        right=Side(style="thin"),
        top=Side(style="thin"),
        bottom=Side(style="thin"),
    )
    for col_num, header in enumerate(headers, 1):
        cell = ws.cell(row=1, column=col_num, value=header)
        cell.font = header_font
        cell.fill = header_fill
        cell.alignment = Alignment(horizontal="center", vertical="center")
        cell.border = thin_border


def _auto_width(ws):
    for col in ws.columns:
        max_len = max(len(str(cell.value or "")) for cell in col)
        ws.column_dimensions[col[0].column_letter].width = min(max_len + 4, 50)


def _excel_response(wb, filename):
    buf = io.BytesIO()
    wb.save(buf)
    buf.seek(0)
    response = HttpResponse(
        buf.getvalue(),
        content_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
    )
    response["Content-Disposition"] = f'attachment; filename="{filename}"'
    return response


def _pdf_response(html_string, filename):
    pdf = HTML(string=html_string).write_pdf()
    response = HttpResponse(pdf, content_type="application/pdf")
    response["Content-Disposition"] = f'attachment; filename="{filename}"'
    return response


# ── Register 1: Bolnavi ──────────────────────────────────────────────

@login_required
def bolnavi_export_excel(request):
    search = request.GET.get("search", "")
    qs = _filter_qs(RegistruBolnavi.objects.all(), search)

    wb = Workbook()
    ws = wb.active
    ws.title = "Registru Bolnavi"

    headers = ["Nr.", "Nume", "Prenume", "Patronimicul", "Adresare",
               "Grupa Acad.", "Diagnosticul", "Indicații", "Data"]
    _style_header(ws, headers)

    for i, e in enumerate(qs, 1):
        ws.append([
            i, e.nume, e.prenume, e.patronimicul, e.adresare or "",
            e.grupa_academica, e.diagnosticul, e.indicatii,
            e.created_at.strftime("%d.%m.%Y"),
        ])

    _auto_width(ws)
    return _excel_response(wb, "registru_bolnavi.xlsx")


@login_required
def bolnavi_export_pdf(request):
    search = request.GET.get("search", "")
    qs = _filter_qs(RegistruBolnavi.objects.all(), search)

    html_string = render_to_string("registre/_export_pdf.html", {
        "entries": qs,
        "title": "Registrul de evidență a bolnavilor la domiciliu și tratament staționar",
        "register_type": "bolnavi",
    })
    return _pdf_response(html_string, "registru_bolnavi.pdf")


# ── Register 2: Certificate ──────────────────────────────────────────

@login_required
def certificate_export_excel(request):
    search = request.GET.get("search", "")
    qs = _filter_qs(RegistruCertificate.objects.all(), search)

    wb = Workbook()
    ws = wb.active
    ws.title = "Registru Certificate"

    headers = ["Nr.", "Nume", "Prenume", "Patronimicul", "Adresare",
               "Grupa Acad.", "Diagnosticul", "Data început", "Data sfârșit",
               "Număr zile", "Data"]
    _style_header(ws, headers)

    for i, e in enumerate(qs, 1):
        ws.append([
            i, e.nume, e.prenume, e.patronimicul, e.adresare or "",
            e.grupa_academica, e.diagnosticul,
            e.data_inceput.strftime("%d.%m.%Y") if e.data_inceput else "",
            e.data_sfarsit.strftime("%d.%m.%Y") if e.data_sfarsit else "",
            e.numar_zile,
            e.created_at.strftime("%d.%m.%Y"),
        ])

    _auto_width(ws)
    return _excel_response(wb, "registru_certificate.xlsx")


@login_required
def certificate_export_pdf(request):
    search = request.GET.get("search", "")
    qs = _filter_qs(RegistruCertificate.objects.all(), search)

    html_string = render_to_string("registre/_export_pdf.html", {
        "entries": qs,
        "title": "Registrul de Evidența a Certificatelor medicale",
        "register_type": "certificate",
    })
    return _pdf_response(html_string, "registru_certificate.pdf")
