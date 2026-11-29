from django.db import models
from django.templatetags.static import static


class Movie(models.Model):
    title = models.CharField(max_length=100)
    genre = models.CharField(max_length=100)
    language = models.CharField(max_length=50)
    duration = models.IntegerField()
    release_date = models.DateField()
    rating = models.IntegerField(default=0)
    poster_url = models.URLField(blank=True)
    description = models.TextField(blank=True)

    @property
    def poster_src(self):
        # Keep the original sample record compatible with existing databases.
        if self.poster_url == "https://image.tmdb.org/t/p/w500/jFt1gS4BGHlK8xt76Y3De6r4I2M.jpg":
            return static("website/images/jawan-poster.jpg")
        return self.poster_url

    def __str__(self):
        return self.title


class Event(models.Model):
    title = models.CharField(max_length=100)
    category = models.CharField(max_length=80)
    city = models.CharField(max_length=80)
    venue = models.CharField(max_length=150)
    event_date = models.DateField()
    price = models.IntegerField(default=0)
    image_url = models.URLField(blank=True)
    description = models.TextField(blank=True)

    @property
    def image_src(self):
        # Existing sample databases may still contain the original remote URL.
        if self.image_url == "https://images.unsplash.com/photo-1585699324551-f6c309136d7b?w=900":
            return static("website/images/events/comedy.svg")
        return self.image_url

    @property
    def image_fallback(self):
        artwork = "comedy.svg" if self.category.lower() == "comedy" else "live-event.svg"
        return static(f"website/images/events/{artwork}")

    def __str__(self):
        return self.title


class Showtime(models.Model):
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE, related_name="showtimes")
    cinema = models.CharField(max_length=100)
    starts_at = models.DateTimeField(db_index=True)
    price = models.PositiveIntegerField(help_text="Ticket price in rupees.")

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=["movie", "cinema", "starts_at"], name="unique_movie_showtime"),
        ]

    def __str__(self):
        return f"{self.movie} · {self.cinema} · {self.starts_at:%d %b %Y %H:%M}"


class Booking(models.Model):
    reference = models.UUIDField(primary_key=True, editable=False)
    showtime = models.ForeignKey(Showtime, on_delete=models.PROTECT)
    total = models.PositiveIntegerField()
    created_at = models.DateTimeField(auto_now_add=True)


class BookedSeat(models.Model):
    booking = models.ForeignKey(Booking, on_delete=models.CASCADE, related_name="seats")
    showtime = models.ForeignKey(Showtime, on_delete=models.PROTECT)
    label = models.CharField(max_length=3)

    class Meta:
        ordering = ["label"]
        constraints = [
            models.UniqueConstraint(fields=["showtime", "label"], name="unique_booked_showtime_seat"),
        ]
