from django.contrib import admin

from .models import Vessel, VesselPosition, VesselType


@admin.register(VesselType)
class VesselTypeAdmin(admin.ModelAdmin):
    list_display = (
        "name",
        "code",
        "color",
        "glb_static_path",
        "glb_waterline_clip",
        "is_active",
    )

    list_filter = ("is_active",)

    fieldsets = (
        (
            None,
            {
                "fields": (
                    "name",
                    "code",
                    "svg_icon",
                    "color",
                    "is_active",
                )
            },
        ),
        (
            "3D Model",
            {
                "fields": (
                    "glb_static_path",
                    "glb_heading_offset_degrees",
                    "glb_rotation_x_degrees",
                    "glb_rotation_y_degrees",
                    "glb_rotation_z_degrees",
                    "glb_altitude_meters",
                    "glb_vertical_scale",
                    "glb_waterline_clip",
                    "glb_scale_multiplier",
                )
            },
        ),
    )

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
