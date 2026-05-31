from django.shortcuts import render


def dashboard_view(request):
    context = {
        "active_vessels": 128,
        "ports_monitored": 12,
        "active_alerts": 3,
        "maritime_zones": 8,
    }

    return render(request, "dashboard/index.html", context)
