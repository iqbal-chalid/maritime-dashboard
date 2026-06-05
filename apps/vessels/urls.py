# apps/vessel/urls.py
from django.urls import path
from .views import VesselListAPIView, VesselDetailAPIView

urlpatterns = [
    path(
        "vessels/",
        VesselListAPIView.as_view(),
        name="vessel-list",
    ),
    path(
        "vessels/<int:pk>/",  # <-- Removed the redundant 'api/' prefix
        VesselDetailAPIView.as_view(),
        name="vessel-detail",  # <-- Added matching name identifier
    ),
]
