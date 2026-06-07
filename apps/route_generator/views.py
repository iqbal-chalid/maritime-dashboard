from django.contrib.auth.decorators import login_required
from django.shortcuts import render

from .models import Route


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

from django.http import JsonResponse
from django.views.decorators.http import require_POST
from django.views.decorators.csrf import csrf_exempt
import json

from .models import Route, RouteNode


@require_POST
def save_route(request, route_id):

    payload = json.loads(request.body)

    print(f"{payload=}")

    route = Route.objects.get(id=route_id)

    for node_data in payload["nodes"]:

        node = RouteNode.objects.get(id=node_data["id"])

        node.latitude = node_data["latitude"]
        node.longitude = node_data["longitude"]

        node.save()

    return JsonResponse({"success": True})
