from datetime import date
from uuid import uuid4

from django.db import IntegrityError, transaction
from django.http import Http404
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from django.views.decorators.http import require_http_methods, require_safe

from .models import BookedSeat, Booking, Movie, Showtime

ROWS = "ABCDEF"
SEATS_BY_ROW = {row: [f"{row}{number}" for number in range(1, 9)] for row in ROWS}
SEAT_LABELS = {label for labels in SEATS_BY_ROW.values() for label in labels}
MAX_SEATS = 8


@require_safe
def showtimes(request, movie_id):
    movie = get_object_or_404(Movie, pk=movie_id)
    shows = list(movie.showtimes.filter(starts_at__gt=timezone.now()).order_by("starts_at", "cinema"))
    dates = sorted({timezone.localtime(show.starts_at).date() for show in shows})
    try:
        selected_date = date.fromisoformat(request.GET.get("date", ""))
    except ValueError:
        selected_date = None
    if selected_date not in dates:
        selected_date = dates[0] if dates else None

    cinemas = {}
    for show in shows:
        if timezone.localtime(show.starts_at).date() == selected_date:
            cinemas.setdefault(show.cinema, []).append(show)

    return render(request, "website/booking/showtimes.html", {
        "movie": movie,
        "dates": dates,
        "selected_date": selected_date,
        "cinemas": cinemas.items(),
    })


def unavailable_seats(show):
    return set(BookedSeat.objects.filter(showtime=show).values_list("label", flat=True))


def seat_picker(request, show, selected=(), error="", status=200):
    booked = unavailable_seats(show)
    rows = [
        (row, [
            {"label": label, "booked": label in booked, "selected": label in selected}
            for label in labels
        ])
        for row, labels in SEATS_BY_ROW.items()
    ]
    return render(request, "website/booking/seats.html", {
        "show": show, "rows": rows, "limit": MAX_SEATS, "error": error,
    }, status=status)
