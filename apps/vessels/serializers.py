# apps/vessel/serializers.py

from rest_framework import serializers

from .models import Vessel, VesselRouteHeader, VesselRouteWaypoint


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


class VesselDetailSerializer(serializers.ModelSerializer):
    # Map the model's latest properties to the clean naming conventions expected by your frontend
    speed = serializers.FloatField(source="latest_speed")
    heading = serializers.FloatField(source="latest_heading")
    last_update = serializers.DateTimeField(source="latest_position_time")

    # Construct the coordinates property dynamically as an array: [longitude, latitude]
    coordinates = serializers.SerializerMethodField()

    class Meta:
        model = Vessel
        fields = [
            "id",
            "name",
            "imo",
            "mmsi",
            "vessel_type",
            "destination",
            "speed",
            "heading",
            "coordinates",
            "last_update",
        ]

    def get_coordinates(self, obj):
        if obj.latest_longitude is not None and obj.latest_latitude is not None:
            return [obj.latest_longitude, obj.latest_latitude]
        return None


class WaypointSerializer(serializers.ModelSerializer):
    class Meta:
        model = VesselRouteWaypoint
        fields = [
            "sequence_order",
            "latitude",
            "longitude",
            "waypoint_name",
            "estimated_time_of_arrival",
            "planned_speed_knots",
        ]


class RouteHeaderSerializer(serializers.ModelSerializer):
    waypoints = WaypointSerializer(many=True, read_only=True)

    class Meta:
        model = VesselRouteHeader
        fields = ["route_type", "is_current", "waypoints"]


class VesselDetailSerializer(serializers.ModelSerializer):
    # Dynamic fields to find the current routes
    actual_route = serializers.SerializerMethodField()
    planned_route = serializers.SerializerMethodField()
    coordinates = serializers.SerializerMethodField()

    class Meta:
        model = Vessel
        fields = [
            "id",
            "mmsi",
            "imo",
            "name",
            "destination",
            "latest_speed",
            "latest_heading",
            "coordinates",
            "actual_route",
            "planned_route",
        ]

    def get_coordinates(self, obj):
        return [obj.latest_longitude, obj.latest_latitude]

    def get_actual_route(self, obj):
        route = obj.route_headers.filter(route_type="actual", is_current=True).first()
        if route:
            return RouteHeaderSerializer(route).data
        return None

    def get_planned_route(self, obj):
        route = obj.route_headers.filter(route_type="planned", is_current=True).first()
        if route:
            return RouteHeaderSerializer(route).data
        return None
