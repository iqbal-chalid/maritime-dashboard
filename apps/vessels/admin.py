from django.contrib import admin

from .models import Vessel, VesselPosition, VesselType


@admin.register(VesselType)
class VesselTypeAdmin(admin.ModelAdmin):
    list_display = (
        "name",
        "code",
        "color",
        "is_active",
    )

    list_filter = ("is_active",)

    search_fields = (
        "name",
        "code",
    )

    ordering = ("name",)


@admin.register(Vessel)
class VesselAdmin(admin.ModelAdmin):
    list_display = (
        "name",
        "mmsi",
        "vessel_type",
        "latest_speed",
        "latest_position_time",
        "is_active",
    )

    search_fields = (
        "name",
        "mmsi",
        "imo",
    )


@admin.register(VesselPosition)
class VesselPositionAdmin(admin.ModelAdmin):
    list_display = (
        "vessel",
        "latitude",
        "longitude",
        "speed",
        "heading",
        "position_time",
    )

    list_filter = (
        "vessel",
        "position_time",
    )
