from datetime import datetime, time, timedelta

from django.core.management.base import BaseCommand
from django.utils import timezone

from website.models import Movie, Showtime


class Command(BaseCommand):
    help = "Add three days of demo showtimes for movies in the catalog."

    def handle(self, *args, **options):
        today = timezone.localdate()
        created = 0
        for movie in Movie.objects.all():
            for offset in range(3):
                date = today + timedelta(days=offset)
                for cinema, hours, price in (
                    ("CineBook Central · Delhi", (13, 19), 240),
                    ("CineBook Park · Noida", (16, 21), 300),
                ):
                    for hour in hours:
                        starts_at = timezone.make_aware(datetime.combine(date, time(hour)))
                        if starts_at <= timezone.now():
                            continue
                        _, added = Showtime.objects.get_or_create(
                            movie=movie, cinema=cinema, starts_at=starts_at, defaults={"price": price},
                        )
                        created += added
        self.stdout.write(self.style.SUCCESS(f"Added {created} demo showtimes."))
