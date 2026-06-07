from django.contrib import admin

from .models import (
    Location,
    Route,
    RouteNode,
)


class RouteNodeInline(admin.TabularInline):
    model = RouteNode
    extra = 0


@admin.register(Location)
class LocationAdmin(admin.ModelAdmin):
    list_display = (
        "name",
        "latitude",
        "longitude",
    )

    search_fields = ("name",)


@admin.register(Route)
class RouteAdmin(admin.ModelAdmin):
    list_display = (
        "name",
        "created_at",
        "updated_at",
    )

    search_fields = ("name",)

    inlines = [
        RouteNodeInline,
    ]


@admin.register(RouteNode)
class RouteNodeAdmin(admin.ModelAdmin):
    list_display = (
        "route",
        "sequence",
        "latitude",
        "longitude",
        "location",
        "speed",
    )

    list_filter = ("route",)

    search_fields = (
        "route__name",
        "location__name",
    )
