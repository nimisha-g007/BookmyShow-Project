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

    def __str__(self):
        return self.title
