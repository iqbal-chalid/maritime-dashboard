from django.core.management.base import BaseCommand

from apps.alert.models import Alert


class Command(BaseCommand):
    help = "Seed sample alerts"

    def handle(self, *args, **options):

        Alert.objects.all().delete()

        alerts = [
            {
                "vessel_code": "IMO9387421",
                "vessel_name": "PACIFIC_ORCA",
                "severity": "critical",
                "title": "Forbidden Zone Entry",
                "message": "PACIFIC_ORCA entered restricted area.",
            },
            {
                "vessel_code": "IMO9123456",
                "vessel_name": "ATLANTIC_STAR",
                "severity": "warning",
                "title": "Speed Threshold Exceeded",
                "message": "ATLANTIC_STAR exceeded speed threshold.",
            },
            {
                "vessel_code": "IMO9567890",
                "vessel_name": "OCEAN_GUARDIAN",
                "severity": "critical",
                "title": "AIS Signal Lost",
                "message": "AIS signal lost for OCEAN_GUARDIAN.",
            },
            {
                "vessel_code": "IMO9234567",
                "vessel_name": "SEA_EXPLORER",
                "severity": "warning",
                "title": "Approaching Restricted Area",
                "message": "SEA_EXPLORER is approaching a restricted area.",
            },
            {
                "vessel_code": "IMO9345678",
                "vessel_name": "MARINE_VOYAGER",
                "severity": "info",
                "title": "Route Updated",
                "message": "Route update received from MARINE_VOYAGER.",
            },
        ]

        created_count = 0

        for _ in range(6):  # 5 alerts × 6 = 30 alerts
            for alert_data in alerts:
                Alert.objects.create(**alert_data)
                created_count += 1

        self.stdout.write(
            self.style.SUCCESS(f"Successfully created {created_count} alerts.")
        )
