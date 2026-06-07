from django.db import models


class Location(models.Model):
    name = models.CharField(
        max_length=100,
        unique=True,
    )
    latitude = models.FloatField()
    longitude = models.FloatField()
    description = models.TextField(
        blank=True,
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
        return self.name


class Route(models.Model):
    name = models.CharField(
        max_length=100,
        unique=True,
    )
    description = models.TextField(
        blank=True,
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
        return self.name


class RouteNode(models.Model):
    route = models.ForeignKey(
        Route,
        on_delete=models.CASCADE,
        related_name="nodes",
    )
    sequence = models.PositiveIntegerField()
    latitude = models.FloatField()
    longitude = models.FloatField()

    # NEW ATTRIBUTE FIELD: Added speed support per node coordinate item
    speed = models.PositiveIntegerField(
        null=True,
        blank=True,
        help_text="Target speed limit for this node section in km/h",
    )

    location = models.ForeignKey(
        Location,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="route_nodes",
    )

    class Meta:
        ordering = ["route", "sequence"]
        constraints = [
            models.UniqueConstraint(
                fields=["route", "sequence"],
                name="unique_route_sequence",
            )
        ]

    def __str__(self):
        return f"{self.route.name} - WP {self.sequence}"
