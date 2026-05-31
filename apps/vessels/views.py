import json

from django.shortcuts import render
from apps.vessels.models import Vessel


def dashboard_view(request):

    print("dashboard_view")

    vessels = Vessel.objects.filter(is_active=True)

    vessel_data = []

    for vessel in vessels:
        vessel_data.append(
            {
                "id": vessel.id,
                "name": vessel.name,
                "mmsi": vessel.mmsi,
                "speed": vessel.latest_speed,
                "heading": vessel.latest_heading,
                "coordinates": [
                    vessel.latest_longitude,
                    vessel.latest_latitude,
                ],
            }
        )

    context = {"vessels_json": json.dumps(vessel_data)}

    print(context)

    return render(
        request,
        "dashboard/index.html",
        context,
    )
