from django.urls import path
from .views import AlertListAPIView, AlertResolveAPIView

urlpatterns = [
    # Changed from "api/alerts/" to an empty string since the core file will handle the prefix
    path(
        "",
        AlertListAPIView.as_view(),
        name="alert-list",
    ),
    # This remains perfectly untouched
    path("<int:pk>/resolve/", AlertResolveAPIView.as_view(), name="alert-resolve"),
]
