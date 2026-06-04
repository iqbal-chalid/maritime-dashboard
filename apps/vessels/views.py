# apps/vessel/views.py

from rest_framework.generics import ListAPIView

from .models import Vessel
from .serializers import VesselSerializer


class VesselListAPIView(ListAPIView):
    queryset = Vessel.objects.filter(is_active=True).select_related("vessel_type")

    serializer_class = VesselSerializer
