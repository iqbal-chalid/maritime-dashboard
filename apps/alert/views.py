# apps/alerts/views.py

from rest_framework.generics import ListAPIView

from .models import Alert
from .serializers import AlertSerializer


class AlertListAPIView(ListAPIView):
    queryset = Alert.objects.all().order_by("-created_at")
    serializer_class = AlertSerializer
