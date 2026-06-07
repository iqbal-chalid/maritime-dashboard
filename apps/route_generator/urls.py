from django.urls import path

from . import views

app_name = "route_generator"

urlpatterns = [
    path(
        "",
        views.index,
        name="index",
    ),
    path(
        "save/<int:route_id>/",
        views.save_route,
        name="save_route",
    ),
]
