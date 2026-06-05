from django.db import models


class DashboardSetting(models.Model):
    model_enabled = models.BooleanField(
        default=True, help_text="Enable 3D GLB vessel models"
    )

    model_zoom_threshold = models.FloatField(
        default=14.0,
        help_text="Show 3D models when zoom is greater than or equal to this value",
    )

    model_scale_meters = models.FloatField(
        default=350.0, help_text="Base vessel model scale in meters"
    )

    label_zoom_threshold = models.FloatField(
        default=15.5, help_text="Show vessel labels when zoom reaches this value"
    )

    trail_zoom_threshold = models.FloatField(
        default=16.0, help_text="Show vessel trails when zoom reaches this value"
    )

    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Dashboard Setting"
        verbose_name_plural = "Dashboard Settings"

    def __str__(self):
        return "Dashboard Settings"


class LocationBookmark(models.Model):
    name = models.CharField(max_length=100)

    latitude = models.FloatField()
    longitude = models.FloatField()

    zoom = models.FloatField(default=11)
    pitch = models.FloatField(default=0)
    bearing = models.FloatField(default=0)

    display_order = models.IntegerField(default=0)
    is_active = models.BooleanField(default=True)
