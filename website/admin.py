from django.contrib import admin
from .models import Event, Movie, Showtime

@admin.register(Movie)
class MovieAdmin(admin.ModelAdmin):
    list_display = ("title", "genre", "language", "release_date", "rating")
    search_fields = ("title", "genre", "language")
    list_filter = ("genre", "language")

@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = ("title", "category", "city", "event_date", "price")
    search_fields = ("title", "category", "city")
    list_filter = ("category", "city")


@admin.register(Showtime)
class ShowtimeAdmin(admin.ModelAdmin):
    list_display = ("movie", "cinema", "starts_at", "price")
    list_filter = ("cinema", "starts_at")
    search_fields = ("movie__title", "cinema")
