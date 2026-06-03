from django.urls import path
from .views import glb_viewer, glb_icon_viewer

urlpatterns = [
    path("glb/", glb_viewer, name="glb_viewer"),
    path("glb_icon/", glb_icon_viewer, name="glb_icon_viewer"),
]
