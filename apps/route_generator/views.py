import json
from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from .models import Route
from .models import Route, RouteNode


@login_required
def index(request):

    routes = []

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

    # Remove existing nodes
    route.nodes.all().delete()

    # Recreate nodes from payload
    for sequence, node_data in enumerate(
        payload["nodes"],
        start=1,
    ):

        RouteNode.objects.create(
            route=route,
            sequence=sequence,
            latitude=node_data["latitude"],
            longitude=node_data["longitude"],
        )

    return JsonResponse(
        {
            "success": True,
            "node_count": len(payload["nodes"]),
        }
    )
