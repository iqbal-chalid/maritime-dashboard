from django.contrib import admin
from .models import DashboardSetting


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
