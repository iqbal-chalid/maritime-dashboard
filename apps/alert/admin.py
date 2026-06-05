from django.contrib import admin

from .models import Alert


@admin.register(Alert)
class AlertAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "vessel_code",
        "vessel_name",
        "severity",
        "title",
        "created_at",
        "is_resolved",
    )

    list_filter = (
        "severity",
        "created_at",
    )

    search_fields = (
        "vessel_code",
        "vessel_name",
        "title",
        "message",
    )

    ordering = ("-created_at",)

    readonly_fields = ("created_at",)
