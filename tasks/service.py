from django.db.models import Count
from .models import Application


def get_filtered_applications(status=None, search=None):
    queryset = Application.objects.select_related("company").order_by("-id")

    if status and status != "ALL":
        queryset = queryset.filter(status=status.upper())

    if search:
        queryset = queryset.filter(role_title__icontains=search) | queryset.filter(
            company__name__icontains=search
        )

    return queryset


def get_application_summary():
    counts = Application.objects.values("status").annotate(total=Count("id"))
    summary = {
        "total": Application.objects.count(),
        "APPLIED": 0,
        "INTERVIEW": 0,
        "OFFER": 0,
        "REJECTED": 0,
    }
    for row in counts:
        summary[row["status"]] = row["total"]
    return summary