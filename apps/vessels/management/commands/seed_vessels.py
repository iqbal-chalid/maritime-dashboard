from datetime import timedelta

from django.core.management.base import BaseCommand
from django.utils import timezone

from apps.vessels.models import (
    Vessel,
    VesselPosition,
    VesselType,
)


class Command(BaseCommand):
    help = "Seed sample vessels"

    def handle(self, *args, **kwargs):

        vessel_types = {
            "Cargo": {
                "code": "cargo",
                "color": "#3b82f6",
            },
            "Bulk Carrier": {
                "code": "bulk-carrier",
                "color": "#8b5cf6",
            },
            "Container": {
                "code": "container",
                "color": "#10b981",
            },
        }

        vessel_type_map = {}

        for name, data in vessel_types.items():

            vessel_type, _ = VesselType.objects.get_or_create(
                code=data["code"],
                defaults={
                    "name": name,
                    "color": data["color"],
                    "is_active": True,
                },
            )

            vessel_type_map[name] = vessel_type

        vessels_data = [
            {
                "mmsi": "525015000",
                "name": "MV Jakarta Star",
                "vessel_type": "Cargo",
                "destination": "Tanjung Priok",
                "lat": -6.055,
                "lng": 106.765,
                "speed": 12.4,
                "heading": 45,
            },
            {
                "mmsi": "525015001",
                "name": "MV Sunda Trader",
                "vessel_type": "Bulk Carrier",
                "destination": "Merak",
                "lat": -6.045,
                "lng": 106.790,
                "speed": 8.2,
                "heading": 135,
            },
            {
                "mmsi": "525015002",
                "name": "MV Nusantara",
                "vessel_type": "Container",
                "destination": "Singapore",
                "lat": -6.060,
                "lng": 106.815,
                "speed": 15.1,
                "heading": 270,
            },
        ]

        for vessel_data in vessels_data:

            vessel_type = vessel_type_map.get(vessel_data["vessel_type"])

            vessel, created = Vessel.objects.update_or_create(
                mmsi=vessel_data["mmsi"],
                defaults={
                    "name": vessel_data["name"],
                    "vessel_type": vessel_type,
                    "destination": vessel_data["destination"],
                    "latest_latitude": vessel_data["lat"],
                    "latest_longitude": vessel_data["lng"],
                    "latest_speed": vessel_data["speed"],
                    "latest_heading": vessel_data["heading"],
                    "latest_course": vessel_data["heading"],
                    "latest_position_time": timezone.now(),
                    "is_active": True,
                },
            )

            self.stdout.write(self.style.SUCCESS(f"Created vessel: {vessel.name}"))

            VesselPosition.objects.filter(vessel=vessel).delete()

            for i in range(5):

                VesselPosition.objects.create(
                    vessel=vessel,
                    latitude=vessel_data["lat"] - (i * 0.002),
                    longitude=vessel_data["lng"] - (i * 0.002),
                    speed=vessel_data["speed"],
                    heading=vessel_data["heading"],
                    course=vessel_data["heading"],
                    position_time=timezone.now() - timedelta(minutes=i * 10),
                )

        self.stdout.write(self.style.SUCCESS("Successfully seeded vessels"))
