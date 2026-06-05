from django.core.management.base import BaseCommand

from apps.dashboard.models import LocationBookmark

LOCATIONS = [
    {
        "name": "Jakarta Seaport",
        "latitude": -6.104,
        "longitude": 106.886,
        "zoom": 11,
        "pitch": 45,
        "bearing": 0,
        "display_order": 1,
    },
    {
        "name": "Surabaya Seaport",
        "latitude": -7.204,
        "longitude": 112.734,
        "zoom": 11,
        "pitch": 45,
        "bearing": 0,
        "display_order": 2,
    },
    {
        "name": "Makassar Seaport",
        "latitude": -5.138,
        "longitude": 119.408,
        "zoom": 11,
        "pitch": 45,
        "bearing": 0,
        "display_order": 3,
    },
    {
        "name": "Bali Seaport",
        "latitude": -8.747,
        "longitude": 115.217,
        "zoom": 11,
        "pitch": 45,
        "bearing": 0,
        "display_order": 4,
    },
    {
        "name": "Singapore Port",
        "latitude": 1.264,
        "longitude": 103.840,
        "zoom": 11,
        "pitch": 45,
        "bearing": 0,
        "display_order": 5,
    },
]


class Command(BaseCommand):
    help = "Seed location bookmarks"

    def handle(self, *args, **options):
        for item in LOCATIONS:
            obj, created = LocationBookmark.objects.update_or_create(
                name=item["name"],
                defaults={
                    "latitude": item["latitude"],
                    "longitude": item["longitude"],
                    "zoom": item["zoom"],
                    "pitch": item["pitch"],
                    "bearing": item["bearing"],
                    "display_order": item["display_order"],
                    "is_active": True,
                },
            )

            action = "Created" if created else "Updated"

            self.stdout.write(self.style.SUCCESS(f"{action}: {obj.name}"))

        self.stdout.write(self.style.SUCCESS("Location bookmarks seeded successfully."))
