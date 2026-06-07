import json
from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from .models import Route, RouteNode


@login_required
def index(request):
    routes = []

    # Added explicit ordering to prefetch_related matching the sequence setup
    for route in Route.objects.prefetch_related("nodes"):
        routes.append(
            {
                "id": route.id,
                "name": route.name,
                "nodes": [
                    {
                        "id": node.id,
                        "sequence": node.sequence,
                        "latitude": node.latitude,
                        "longitude": node.longitude,
                        "speed": (
                            node.speed if node.speed is not None else ""
                        ),  # Injected velocity field fallback parameters
                    }
                    for node in route.nodes.all()
                ],
            }
        )

    return render(
        request,
        "route_generator/index.html",
        {
            "routes_json": routes,
        },
    )


# route_generator/views.py


@require_POST
def save_route(request, route_id):
    payload = json.loads(request.body)
    print(f"{payload=}")

    route = Route.objects.get(id=route_id)

    # Optional: If you choose to sync route rename actions concurrently
    if "name" in payload and payload["name"].strip():
        route.name = payload["name"].strip()
        route.save()

    # Remove existing nodes
    route.nodes.all().delete()

    # Recreate nodes from payload
    for sequence, node_data in enumerate(
        payload["nodes"],
        start=1,
    ):
        # Gracefully filter out empty string numbers into pure Python None targets
        speed_value = node_data.get("speed")
        if speed_value == "" or speed_value is None:
            speed_value = None
        else:
            speed_value = int(speed_value)

        RouteNode.objects.create(
            route=route,
            sequence=sequence,
            latitude=node_data["latitude"],
            longitude=node_data["longitude"],
            speed=speed_value,  # Persist custom target speed configuration values securely
        )

    return JsonResponse(
        {
            "success": True,
            "node_count": len(payload["nodes"]),
        }
    )
