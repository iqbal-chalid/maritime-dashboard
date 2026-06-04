# apps/alerts/urls.py

from django.urls import path

from .views import AlertListAPIView

urlpatterns = [
    path(
        "api/alerts/",
        AlertListAPIView.as_view(),
        name="alert-list",
    ),
]
