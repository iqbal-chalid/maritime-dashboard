from django.db import models

# Create your models here.
from django.db import models


class VesselType(models.Model):
    name = models.CharField(max_length=100, unique=True)
    code = models.SlugField(unique=True)

    svg_icon = models.FileField(
        upload_to="vessel_types/icons/",
        blank=True,
        null=True,
    )

    color = models.CharField(
        max_length=20,
        default="#3b82f6",
    )

    glb_static_path = models.CharField(
        max_length=255,
        default="/static/glb/container_ship-v1.glb",
        help_text="Static URL for this vessel type's GLB model.",
    )

    glb_heading_offset_degrees = models.FloatField(
        default=180,
        help_text="Degrees added to AIS heading so the GLB bow points correctly.",
    )

    glb_rotation_x_degrees = models.FloatField(
        default=90,
        help_text="Model-local X rotation applied before map heading.",
    )

    glb_rotation_y_degrees = models.FloatField(
        default=-90,
        help_text="Model-local Y rotation applied before map heading.",
    )

    glb_rotation_z_degrees = models.FloatField(
        default=0,
        help_text="Model-local Z rotation applied before map heading.",
    )

    glb_altitude_meters = models.FloatField(
        default=0,
        help_text="Model altitude above the map surface in meters.",
    )

    glb_vertical_scale = models.FloatField(
        default=1,
        help_text="Vertical squash/stretch for the model after orientation.",
    )

    glb_waterline_clip = models.FloatField(
        default=0.03,
        help_text="Normalized amount of lower hull hidden by the waterline.",
    )

    glb_scale_multiplier = models.FloatField(
        default=1,
        help_text="Extra size multiplier for this vessel type.",
    )

    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.name


class Vessel(models.Model):
    """
    Vessel master data + latest known position.
    Optimized for map rendering.
    """

    mmsi = models.CharField(
        max_length=20,
        unique=True,
        db_index=True,
    )

    imo = models.CharField(
        max_length=20,
        blank=True,
    )

    name = models.CharField(
        max_length=255,
    )

    vessel_type = models.ForeignKey(
        VesselType,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="vessels",
    )

    destination = models.CharField(
        max_length=255,
        blank=True,
    )

    latest_latitude = models.FloatField(
        null=True,
        blank=True,
    )

    latest_longitude = models.FloatField(
        null=True,
        blank=True,
    )

    latest_speed = models.FloatField(
        default=0,
    )

    latest_heading = models.FloatField(
        default=0,
    )

    latest_course = models.FloatField(
        default=0,
    )

    latest_position_time = models.DateTimeField(
        null=True,
        blank=True,
    )

    is_active = models.BooleanField(
        default=True,
    )

    created_at = models.DateTimeField(
        auto_now_add=True,
    )

    updated_at = models.DateTimeField(
        auto_now=True,
    )

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return f"{self.name} ({self.mmsi})"


class VesselPosition(models.Model):
    """
    Historical vessel positions.
    Used for playback, analytics and track visualization.
    """

    vessel = models.ForeignKey(
        Vessel,
        on_delete=models.CASCADE,
        related_name="positions",
    )

    latitude = models.FloatField()

    longitude = models.FloatField()

    speed = models.FloatField(
        default=0,
    )

    heading = models.FloatField(
        default=0,
    )

    course = models.FloatField(
        default=0,
    )

    position_time = models.DateTimeField()

    created_at = models.DateTimeField(
        auto_now_add=True,
    )

    class Meta:
        ordering = ["-position_time"]

        indexes = [
            models.Index(fields=["vessel", "-position_time"]),
            models.Index(fields=["position_time"]),
        ]

    def __str__(self):
        return (
            f"{self.vessel.name} "
            f"({self.latitude}, {self.longitude}) "
            f"@ {self.position_time}"
        )
