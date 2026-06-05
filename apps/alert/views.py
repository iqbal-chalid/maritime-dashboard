from rest_framework.generics import ListAPIView
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404

from .models import Alert
from .serializers import AlertSerializer


class AlertListAPIView(ListAPIView):
    """
    Returns only active, unresolved alerts to the dashboard feed.
    """

    serializer_class = AlertSerializer

    def get_queryset(self):
        # Dynamically filters out anything where is_resolved=True
        return Alert.objects.filter(is_resolved=False).order_by("-created_at")


class AlertResolveAPIView(APIView):
    """
    Endpoint to mark a specific alert as resolved.
    """

    def post(self, request, pk):
        # Fetch the target alert instance safely or throw a 404 error
        alert = get_object_or_404(Alert, pk=pk)
        alert.is_resolved = True
        alert.save()

        return Response(
            {"status": "success", "message": f"Alert {pk} has been resolved."},
            status=status.HTTP_200_OK,
        )
