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


# ==========================================
# NEW MODELS FOR ACTUAL AND PLANNED ROUTES
# ==========================================


class VesselRouteHeader(models.Model):
    """
    Acts as a container for a full journey path.
    A single vessel can have one 'actual' and one 'planned' current route.
    """

    ROUTE_TYPE_CHOICES = [
        ("actual", "Actual Route"),
        ("planned", "Planned Route"),
    ]

    vessel = models.ForeignKey(
        Vessel,
        on_delete=models.CASCADE,
        related_name="route_headers",
    )

    route_type = models.CharField(
        max_length=10,
        choices=ROUTE_TYPE_CHOICES,
    )

    # Useful to distinguish old voyages from the active one
    is_current = models.BooleanField(
        default=True,
        help_text="Is this the route for the active voyage?",
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        indexes = [
            models.Index(fields=["vessel", "route_type", "is_current"]),
        ]
        verbose_name = "Vessel Route Header"
        verbose_name_plural = "Vessel Route Headers"

    def __str__(self):
        status = "Active" if self.is_current else "Archived"
        return f"{self.vessel.name} - {self.get_route_type_display()} ({status})"


class VesselRouteWaypoint(models.Model):
    """
    Individual coordinates that form the linear path of a route.
    Ordered sequentially via 'sequence_order'.
    """

    route_header = models.ForeignKey(
        VesselRouteHeader,
        on_delete=models.CASCADE,
        related_name="waypoints",
    )

    sequence_order = models.PositiveIntegerField(
        help_text="The order of this point in the line path (e.g. 0, 1, 2...)."
    )

    latitude = models.FloatField()
    longitude = models.FloatField()

    # Optional metadata that adds high value to tracking journeys
    waypoint_name = models.CharField(
        max_length=100,
        blank=True,
        null=True,
        help_text="e.g., 'Suez Canal Checkpoint' or 'Port of Rotterdam Approach'",
    )

    estimated_time_of_arrival = models.DateTimeField(
        blank=True,
        null=True,
        help_text="Particularly useful for planned routes.",
    )

    planned_speed_knots = models.FloatField(
        blank=True,
        null=True,
    )

    class Meta:
        ordering = ["sequence_order"]
        # Enforces that no two points in the same route can share the same order index
        unique_together = (("route_header", "sequence_order"),)
        verbose_name = "Vessel Route Waypoint"
        verbose_name_plural = "Vessel Route Waypoints"

    def __str__(self):
        return f"{self.route_header.vessel.name} [{self.route_header.route_type}] #{self.sequence_order}"
