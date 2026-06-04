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

        glb_presets = [
            {
                "name": "Container Ship",
                "glb_static_path": "/static/glb/container_ship-v1.glb",
                "rotation": (90, -90, 0),
                "heading_offset": 180,
                "waterline_clip": 0.03,
                "scale_multiplier": 1,
            },
            {
                "name": "Dutch Ship",
                "glb_static_path": "/static/glb/dutch_ship-v2.glb",
                "rotation": (90, -90, 0),
                "heading_offset": 180,
                "waterline_clip": 0.04,
                "scale_multiplier": 1,
            },
            {
                "name": "Animated Yacht",
                "glb_static_path": "/static/glb/animated_yacht-v1.glb",
                "rotation": (0, 0, 0),
                "heading_offset": 180,
                "waterline_clip": 0.01,
                "scale_multiplier": 0.85,
            },
            {
                "name": "Animated Yacht Raw",
                "glb_static_path": "/static/glb/animated_yacht.glb",
                "rotation": (0, 0, 0),
                "heading_offset": 180,
                "waterline_clip": 0.01,
                "scale_multiplier": 0.85,
            },
            {
                "name": "Trawler",
                "glb_static_path": "/static/glb/trawler-v1.glb",
                "rotation": (90, -90, 0),
                "heading_offset": 180,
                "waterline_clip": 0.02,
                "scale_multiplier": 0.9,
            },
            {
                "name": "Trawler Raw",
                "glb_static_path": "/static/glb/trawler.glb",
                "rotation": (90, -90, 0),
                "heading_offset": 180,
                "waterline_clip": 0.02,
                "scale_multiplier": 0.9,
            },
            {
                "name": "Viking Ship",
                "glb_static_path": "/static/glb/viking_ship.glb",
                "rotation": (90, -90, 0),
                "heading_offset": 180,
                "waterline_clip": 0.025,
                "scale_multiplier": 0.9,
            },
            {
                "name": "Fishing Ship",
                "glb_static_path": "/static/glb/fishing_ship_game-ready_asset.glb",
                "rotation": (90, -90, 0),
                "heading_offset": 180,
                "waterline_clip": 0.03,
                "scale_multiplier": 0.8,
            },
        ]

        colors = [
            "#3b82f6",
            "#8b5cf6",
            "#10b981",
            "#f97316",
            "#06b6d4",
            "#eab308",
            "#ec4899",
            "#22c55e",
            "#6366f1",
            "#ef4444",
        ]

        vessel_types = []

        for index in range(20):
            preset = glb_presets[index % len(glb_presets)]
            rotation_x, rotation_y, rotation_z = preset["rotation"]

            vessel_types.append(
                {
                    "name": f"Demo Type {index + 1:02d} - {preset['name']}",
                    "code": f"demo-type-{index + 1:02d}",
                    "color": colors[index % len(colors)],
                    "glb_static_path": preset["glb_static_path"],
                    "glb_heading_offset_degrees": preset["heading_offset"],
                    "glb_rotation_x_degrees": rotation_x,
                    "glb_rotation_y_degrees": rotation_y,
                    "glb_rotation_z_degrees": rotation_z,
                    "glb_altitude_meters": 0,
                    "glb_vertical_scale": 1,
                    "glb_waterline_clip": preset["waterline_clip"],
                    "glb_scale_multiplier": preset["scale_multiplier"],
                }
            )

        vessel_type_map = {}

        for data in vessel_types:

            vessel_type, _ = VesselType.objects.update_or_create(
                code=data["code"],
                defaults={
                    "name": data["name"],
                    "color": data["color"],
                    "glb_static_path": data["glb_static_path"],
                    "glb_heading_offset_degrees": data["glb_heading_offset_degrees"],
                    "glb_rotation_x_degrees": data["glb_rotation_x_degrees"],
                    "glb_rotation_y_degrees": data["glb_rotation_y_degrees"],
                    "glb_rotation_z_degrees": data["glb_rotation_z_degrees"],
                    "glb_altitude_meters": data["glb_altitude_meters"],
                    "glb_vertical_scale": data["glb_vertical_scale"],
                    "glb_waterline_clip": data["glb_waterline_clip"],
                    "glb_scale_multiplier": data["glb_scale_multiplier"],
                    "is_active": True,
                },
            )

            vessel_type_map[data["name"]] = vessel_type

        base_lat = -6.088235
        base_lng = 106.781388
        headings = [0, 25, 45, 70, 90, 120, 145, 180, 210, 235, 270, 300, 330]
        vessels_data = []

        for index, data in enumerate(vessel_types):
            row = index // 5
            col = index % 5

            vessels_data.append(
                {
                    "mmsi": f"525015{index:03d}",
                    "name": f"Demo Vessel {index + 1:02d}",
                    "vessel_type": data["name"],
                    "destination": "Demo Anchorage",
                    "lat": base_lat + ((row - 1.5) * 0.009),
                    "lng": base_lng + ((col - 2) * 0.014),
                    "speed": 6 + (index % 8) * 1.3,
                    "heading": headings[index % len(headings)],
                }
            )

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
