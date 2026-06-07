from django.core.management.base import BaseCommand

from apps.route_generator.models import (
    Route,
    RouteNode,
)


class Command(BaseCommand):
    help = "Seed generated routes"

    def create_route(self, name, coordinates):
        route, _ = Route.objects.get_or_create(
            name=name,
            defaults={
                "description": name,
            },
        )

        route.nodes.all().delete()

        for seq, (lat, lon) in enumerate(coordinates, start=1):
            RouteNode.objects.create(
                route=route,
                sequence=seq,
                latitude=lat,
                longitude=lon,
            )

        self.stdout.write(
            self.style.SUCCESS(f"Created {name} ({len(coordinates)} nodes)")
        )

    def handle(self, *args, **kwargs):

        coastal_route = [
            (-6.104, 106.881),
            (-6.200, 107.250),
            (-6.320, 107.620),
            (-6.420, 108.050),
            (-6.520, 108.430),
            (-6.620, 108.820),
            (-6.710, 109.200),
            (-6.780, 109.650),
            (-6.850, 110.050),
            (-6.930, 110.450),
            (-7.000, 110.900),
            (-7.060, 111.350),
            (-7.120, 111.850),
            (-7.180, 112.150),
            (-7.220, 112.350),
            (-7.240, 112.480),
            (-7.250, 112.600),
            (-7.260, 112.700),
            (-7.270, 112.770),
            (-7.280, 112.790),
        ]

        patrol_route = [
            (-6.104, 106.881),
            (-6.050, 107.100),
            (-6.220, 107.350),
            (-6.100, 107.650),
            (-6.330, 107.950),
            (-6.250, 108.250),
            (-6.500, 108.550),
            (-6.380, 108.850),
            (-6.620, 109.150),
            (-6.500, 109.450),
            (-6.780, 109.750),
            (-6.650, 110.000),
            (-6.900, 110.250),
            (-6.780, 110.550),
            (-7.020, 110.850),
            (-6.920, 111.100),
            (-7.120, 111.350),
            (-7.000, 111.600),
            (-7.180, 111.850),
            (-7.080, 112.050),
            (-7.220, 112.220),
            (-7.140, 112.400),
            (-7.250, 112.560),
            (-7.270, 112.700),
            (-7.280, 112.790),
        ]

        self.create_route(
            "Jakarta-Surabaya Coastal Route",
            coastal_route,
        )

        self.create_route(
            "Jakarta-Surabaya Patrol Route",
            patrol_route,
        )
