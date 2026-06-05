# apps/vessel/views.py

from rest_framework.generics import ListAPIView
from rest_framework.generics import RetrieveAPIView

from .models import Vessel
from .serializers import VesselSerializer
from .serializers import VesselDetailSerializer


class VesselListAPIView(ListAPIView):
    queryset = Vessel.objects.filter(is_active=True).select_related("vessel_type")

    serializer_class = VesselSerializer


class VesselDetailAPIView(RetrieveAPIView):
    queryset = Vessel.objects.all()
    serializer_class = VesselDetailSerializer
