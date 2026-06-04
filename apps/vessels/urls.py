# apps/vessel/urls.py

from django.urls import path

from .views import VesselListAPIView

urlpatterns = [
    path(
        "vessels/",
        VesselListAPIView.as_view(),
        name="vessel-list",
    ),
]
