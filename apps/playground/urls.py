from django.urls import path
from .views import glb_viewer

urlpatterns = [
    path("glb/", glb_viewer, name="glb_viewer"),
]
