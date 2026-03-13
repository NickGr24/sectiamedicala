from django.http import JsonResponse
from django.contrib.auth.decorators import login_required
from django.db.models import Q

from .models import Patient


@login_required
def patient_autocomplete(request):
    q = request.GET.get("q", "").strip()
    if len(q) < 2:
        return JsonResponse([], safe=False)

    patients = Patient.objects.filter(
        Q(nume__istartswith=q) | Q(prenume__istartswith=q)
    )[:15]

    results = [
        {
            "id": p.id,
            "nume": p.nume,
            "prenume": p.prenume,
            "patronimicul": p.patronimicul,
            "grupa_academica": p.grupa_academica,
            "display": str(p),
        }
        for p in patients
    ]
    return JsonResponse(results, safe=False)
