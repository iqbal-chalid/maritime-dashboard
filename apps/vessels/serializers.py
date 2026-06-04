# apps/vessel/serializers.py

from rest_framework import serializers
from .models import Vessel


class VesselSerializer(serializers.ModelSerializer):

    vessel_type = serializers.SerializerMethodField()
    coordinates = serializers.SerializerMethodField()

    speed = serializers.FloatField(
        source="latest_speed",
        read_only=True,
    )

    heading = serializers.FloatField(
        source="latest_heading",
        read_only=True,
    )

    class Meta:
        model = Vessel

        fields = [
            "id",
            "mmsi",
            "imo",
            "name",
            "destination",
            "coordinates",
            "speed",
            "heading",
            "vessel_type",
        ]

    def get_coordinates(self, obj):

        if obj.latest_longitude is None or obj.latest_latitude is None:
            return None

        return [
            obj.latest_longitude,
            obj.latest_latitude,
        ]

    def get_vessel_type(self, obj):

        if not obj.vessel_type:
            return None

        return {
            "name": obj.vessel_type.name,
            "color": obj.vessel_type.color,
            "glb_static_path": obj.vessel_type.glb_static_path,
            "glb_heading_offset_degrees": obj.vessel_type.glb_heading_offset_degrees,
            "glb_rotation_x_degrees": obj.vessel_type.glb_rotation_x_degrees,
            "glb_rotation_y_degrees": obj.vessel_type.glb_rotation_y_degrees,
            "glb_rotation_z_degrees": obj.vessel_type.glb_rotation_z_degrees,
            "glb_altitude_meters": obj.vessel_type.glb_altitude_meters,
            "glb_vertical_scale": obj.vessel_type.glb_vertical_scale,
            "glb_waterline_clip": obj.vessel_type.glb_waterline_clip,
            "glb_scale_multiplier": obj.vessel_type.glb_scale_multiplier,
        }
