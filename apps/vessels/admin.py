from django.contrib import admin
from .models import (
    Vessel,
    VesselPosition,
    VesselRouteHeader,
    VesselRouteWaypoint,
    VesselType,
)


# 1. Waypoint Inline for the Route Header
class VesselRouteWaypointInline(admin.TabularInline):
    model = VesselRouteWaypoint
    extra = 3  # Shows 3 empty rows by default when creating a new route
    fields = (
        "sequence_order",
        "latitude",
        "longitude",
        "waypoint_name",
        "estimated_time_of_arrival",
        "planned_speed_knots",
    )
    ordering = ["sequence_order"]


# 2. Route Header Admin Configuration
@admin.register(VesselRouteHeader)
class VesselRouteHeaderAdmin(admin.ModelAdmin):
    list_display = ("vessel", "route_type", "is_current", "created_at")
    list_filter = ("route_type", "is_current")
    search_fields = ("vessel__name", "vessel__mmsi")

    # This embeds the waypoints right inside the Route Header form
    inlines = [VesselRouteWaypointInline]


# 3. Keep your existing Admin registrations clean (Optional but recommended)
@admin.register(Vessel)
class VesselAdmin(admin.ModelAdmin):
    list_display = ("name", "mmsi", "vessel_type", "latest_position_time")
    search_fields = ("name", "mmsi", "imo")
    list_filter = ("vessel_type", "is_active")


@admin.register(VesselPosition)
class VesselPositionAdmin(admin.ModelAdmin):
    list_display = ("vessel", "latitude", "longitude", "position_time")
    list_filter = ("position_time",)
    search_fields = ("vessel__name", "vessel__mmsi")


# Registering the remaining models normally
admin.site.register(VesselType)
