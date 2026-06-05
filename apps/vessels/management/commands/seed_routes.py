import random
from datetime import timedelta
from django.core.management.base import BaseCommand
from django.utils import timezone

from apps.vessels.models import Vessel, VesselRouteHeader, VesselRouteWaypoint


class Command(BaseCommand):
    help = "Seeds distinct planned and actual routes for all available vessels"

    def handle(self, *args, **options):
        self.stdout.write("Seeding vessel routes...")

        # Fetch all vessels created by your seed_vessels command
        vessels = Vessel.objects.filter(is_active=True)

        if not vessels.exists():
            self.stdout.write(
                self.style.ERROR(
                    "No vessels found in the database. Run seed_vessels first!"
                )
            )
            return

        now = timezone.now()
        routes_created = 0

        for vessel in vessels:
            # Clean up existing routes for this specific vessel to allow re-running
            VesselRouteHeader.objects.filter(vessel=vessel).delete()

            # Fallback coordinates if the vessel data is missing them
            current_lat = vessel.latest_latitude or -6.088235
            current_lng = vessel.latest_longitude or 106.781388
            current_speed = vessel.latest_speed or 12.0

            # =================================================================
            # 1. GENERATE ACTUAL ROUTE (History backtracking into the past)
            # =================================================================
            actual_header = VesselRouteHeader.objects.create(
                vessel=vessel, route_type="actual", is_current=True
            )

            # We generate a historical track of 6 points leading up to its current position
            actual_waypoints = []
            num_actual_points = 6

            for i in range(num_actual_points):
                # Step order needs to be chronological: 0 is oldest, last index is current location
                sequence_order = i
                reverse_index = num_actual_points - 1 - i

                # Backtrack coordinates slightly into the past southwest-ish
                # Add tiny random drift variations (-0.0005 to 0.0005) so lines look hand-driven
                drift_lat = random.uniform(-0.0005, 0.0005)
                drift_lng = random.uniform(-0.0005, 0.0005)

                lat = current_lat - (reverse_index * 0.003) + drift_lat
                lng = current_lng - (reverse_index * 0.004) + drift_lng

                actual_waypoints.append(
                    VesselRouteWaypoint(
                        route_header=actual_header,
                        sequence_order=sequence_order,
                        latitude=lat,
                        longitude=lng,
                    )
                )

            # Bulk create waypoints for optimal SQLite performance
            VesselRouteWaypoint.objects.bulk_create(actual_waypoints)

            # =================================================================
            # 2. GENERATE PLANNED ROUTE (Future trajectory pointing forward)
            # =================================================================
            planned_header = VesselRouteHeader.objects.create(
                vessel=vessel, route_type="planned", is_current=True
            )

            planned_waypoints = []

            # The plan starts exactly where the historical actual route ends (current position)
            # This makes the routes seamlessly join together on your UI map!
            planned_waypoints.append(
                VesselRouteWaypoint(
                    route_header=planned_header,
                    sequence_order=0,
                    latitude=current_lat,
                    longitude=current_lng,
                    waypoint_name="Current Position",
                    estimated_time_of_arrival=now,
                    planned_speed_knots=current_speed,
                )
            )

            # Project 4 future waypoints moving forward Northeast toward their destination
            # We vary the path slightly between vessels using their ID so they don't overlay identically
            vessel_variance = (vessel.id % 5) * 0.001

            future_legs = [
                {
                    "name": "Channel Entry",
                    "hours": 2,
                    "lat_offset": 0.005,
                    "lng_offset": 0.007,
                },
                {
                    "name": "Fairway Checkpoint",
                    "hours": 5,
                    "lat_offset": 0.012,
                    "lng_offset": 0.018,
                },
                {
                    "name": "Pilot Station",
                    "hours": 8,
                    "lat_offset": 0.018,
                    "lng_offset": 0.028,
                },
                {
                    "name": f"{vessel.destination} Berth",
                    "hours": 12,
                    "lat_offset": 0.025,
                    "lng_offset": 0.040,
                },
            ]

            for step_idx, leg in enumerate(future_legs, start=1):
                # Add unique variance to the coordinates so paths diverge cleanly on screen
                lat = current_lat + leg["lat_offset"] + vessel_variance
                lng = current_lng + leg["lng_offset"] - vessel_variance

                planned_waypoints.append(
                    VesselRouteWaypoint(
                        route_header=planned_header,
                        sequence_order=step_idx,
                        latitude=lat,
                        longitude=lng,
                        waypoint_name=leg["name"],
                        estimated_time_of_arrival=now + timedelta(hours=leg["hours"]),
                        planned_speed_knots=max(
                            5.0, current_speed + random.choice([-1.5, 0.0, 1.5])
                        ),
                    )
                )

            VesselRouteWaypoint.objects.bulk_create(planned_waypoints)
            routes_created += 1

        self.stdout.write(
            self.style.SUCCESS(
                f"Successfully seeded routes (Planned & Actual) for {routes_created} vessels!"
            )
        )
