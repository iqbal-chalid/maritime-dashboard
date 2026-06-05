from django.core.management.base import BaseCommand

from apps.alert.models import Alert


class Command(BaseCommand):
    help = "Seed sample alerts with exact severity distribution constraints"

    def handle(self, *args, **options):
        # Flush the old log records
        Alert.objects.all().delete()

        # Separated categories to systematically fulfill the numeric constraint rules
        critical_templates = [
            {
                "vessel_code": "IMO9387421",
                "vessel_name": "PACIFIC_ORCA",
                "severity": "critical",
                "title": "Forbidden Zone Entry",
                "message": "PACIFIC_ORCA entered restricted area.",
                "is_resolved": False,
            },
            {
                "vessel_code": "IMO9567890",
                "vessel_name": "OCEAN_GUARDIAN",
                "severity": "critical",
                "title": "AIS Signal Lost",
                "message": "AIS signal lost for OCEAN_GUARDIAN.",
                "is_resolved": False,
            },
        ]

        warning_templates = [
            {
                "vessel_code": "IMO9123456",
                "vessel_name": "ATLANTIC_STAR",
                "severity": "warning",
                "title": "Speed Threshold Exceeded",
                "message": "ATLANTIC_STAR exceeded speed threshold.",
                "is_resolved": False,
            },
            {
                "vessel_code": "IMO9234567",
                "vessel_name": "SEA_EXPLORER",
                "severity": "warning",
                "title": "Approaching Restricted Area",
                "message": "SEA_EXPLORER is approaching a restricted area.",
                "is_resolved": False,
            },
        ]

        created_count = 0

        # Exact generation of 4 Critical entries (Loops 2 templates × 2 times)
        for _ in range(2):
            for alert_data in critical_templates:
                Alert.objects.create(**alert_data)
                created_count += 1

        # Exact generation of 12 Warning entries (Loops 2 templates × 6 times)
        for _ in range(6):
            for alert_data in warning_templates:
                Alert.objects.create(**alert_data)
                created_count += 1

        self.stdout.write(
            self.style.SUCCESS(
                f"Successfully seeded dashboard context data! "
                f"Total: {created_count} alerts (4 Critical, 12 Warning)."
            )
        )
