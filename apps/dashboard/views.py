from django.shortcuts import render
from django.contrib.auth.decorators import login_required

from apps.dashboard.models import DashboardSetting, LocationBookmark
from apps.vessels.models import Vessel, VesselType

import json


@login_required
def dashboard_view(request):

    dashboard_setting, _ = DashboardSetting.objects.get_or_create(
        pk=1,
        defaults={
            "model_enabled": True,
            "model_zoom_threshold": 14.0,
            "model_scale_meters": 350.0,
        },
    )

    vessel_types = VesselType.objects.filter(is_active=True)

    vessels = Vessel.objects.filter(
        is_active=True,
        vessel_type__is_active=True,
    ).select_related("vessel_type")

    location_bookmarks = LocationBookmark.objects.filter(is_active=True).order_by(
        "display_order"
    )

    location_bookmarks_json = [
        {
            "name": bookmark.name,
            "latitude": bookmark.latitude,
            "longitude": bookmark.longitude,
        }
        for bookmark in location_bookmarks
    ]

    vessel_data = []

    for vessel in vessels:

        vessel_type = vessel.vessel_type

        vessel_data.append(
            {
                "id": vessel.id,
                "name": vessel.name,
                "mmsi": vessel.mmsi,
                "destination": vessel.destination,
                "speed": vessel.latest_speed,
                "heading": vessel.latest_heading,
                "course": vessel.latest_course,
                "coordinates": [
                    vessel.latest_longitude,
                    vessel.latest_latitude,
                ],
                "vessel_type": (
                    {
                        "id": vessel_type.id,
                        "name": vessel_type.name,
                        "code": vessel_type.code,
                        "color": vessel_type.color,
                        "svg_icon": (
                            vessel_type.svg_icon.url if vessel_type.svg_icon else None
                        ),
                        "glb_static_path": vessel_type.glb_static_path,
                        "glb_heading_offset_degrees": (
                            vessel_type.glb_heading_offset_degrees
                        ),
                        "glb_rotation_x_degrees": (vessel_type.glb_rotation_x_degrees),
                        "glb_rotation_y_degrees": (vessel_type.glb_rotation_y_degrees),
                        "glb_rotation_z_degrees": (vessel_type.glb_rotation_z_degrees),
                        "glb_altitude_meters": (vessel_type.glb_altitude_meters),
                        "glb_vertical_scale": (vessel_type.glb_vertical_scale),
                        "glb_waterline_clip": (vessel_type.glb_waterline_clip),
                        "glb_scale_multiplier": (vessel_type.glb_scale_multiplier),
                    }
                    if vessel_type
                    else None
                ),
            }
        )

    return render(
        request,
        "dashboard/index.html",
        {
            "vessels_json": vessel_data,
            "dashboard_setting": dashboard_setting,
            "vessel_types": vessel_types,
            "location_bookmarks": location_bookmarks,
            "location_bookmarks_json": location_bookmarks_json,
        },
    )
