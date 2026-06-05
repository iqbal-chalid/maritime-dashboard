from django.contrib import admin
from .models import DashboardSetting
from .models import LocationBookmark


@admin.register(LocationBookmark)
class LocationBookmarkAdmin(admin.ModelAdmin):
    list_display = (
        "name",
        "latitude",
        "longitude",
        "zoom",
        "pitch",
        "bearing",
        "display_order",
        "is_active",
    )

    list_filter = ("is_active",)

    search_fields = ("name",)

    list_editable = (
        "display_order",
        "is_active",
    )

    ordering = (
        "display_order",
        "name",
    )

    fieldsets = (
        (
            "Location",
            {
                "fields": (
                    "name",
                    ("latitude", "longitude"),
                )
            },
        ),
        (
            "Camera View",
            {"fields": (("zoom", "pitch", "bearing"),)},
        ),
        (
            "Display",
            {
                "fields": (
                    "display_order",
                    "is_active",
                )
            },
        ),
    )


@admin.register(DashboardSetting)
class DashboardSettingAdmin(admin.ModelAdmin):
    list_display = (
        "model_enabled",
        "model_zoom_threshold",
        "model_scale_meters",
        "updated_at",
    )

    fieldsets = (
        (
            "3D Models",
            {
                "fields": (
                    "model_enabled",
                    "model_zoom_threshold",
                    "model_scale_meters",
                )
            },
        ),
        (
            "Display Thresholds",
            {
                "fields": (
                    "label_zoom_threshold",
                    "trail_zoom_threshold",
                )
            },
        ),
    )

    def has_add_permission(self, request):
        return DashboardSetting.objects.count() == 0
