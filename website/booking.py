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


@require_http_methods(["GET", "POST"])
def select_seats(request, showtime_id):
    show = get_object_or_404(Showtime.objects.select_related("movie"), pk=showtime_id)
    draft = request.session.get("booking_draft", {})
    same_show = draft.get("show") == show.pk
    step = request.POST.get("step") if request.method == "POST" else None
    reference = request.POST.get("reference", "") if step == "confirm" else ""

    if reference and reference in request.session.get("booking_receipts", []):
        return redirect("booking_confirmation", reference=reference)

    if show.starts_at <= timezone.now():
        return redirect("movie_showtimes", movie_id=show.movie_id)

    if request.method == "GET":
        return seat_picker(request, show, draft["seats"] if same_show else ())

    if step == "review":
        selected = request.POST.getlist("seats")
        if not 1 <= len(selected) <= MAX_SEATS or len(selected) != len(set(selected)) or not set(selected) <= SEAT_LABELS:
            return seat_picker(request, show, selected, f"Choose between 1 and {MAX_SEATS} available seats.", 400)
        if set(selected) & unavailable_seats(show):
            return seat_picker(request, show, selected, "Some of those seats were just booked. Choose new seats.", 409)

        draft = {
            "show": show.pk,
            "reference": str(uuid4()),
            "seats": sorted(selected),
            "unit_price": show.price,
        }
        request.session["booking_draft"] = draft
        return render(request, "website/booking/review.html", {
            "show": show, "draft": draft, "total": show.price * len(selected),
        })

    if step != "confirm" or not same_show or reference != draft.get("reference"):
        return seat_picker(request, show, error="Review your seat selection before confirming.", status=400)

    if draft["unit_price"] != show.price:
        return seat_picker(request, show, draft["seats"], "The ticket price changed. Review your selection again.", 409)

    try:
        with transaction.atomic():
            booking = Booking.objects.create(
                reference=reference, showtime=show, total=show.price * len(draft["seats"]),
            )
            BookedSeat.objects.bulk_create([
                BookedSeat(booking=booking, showtime=show, label=label) for label in draft["seats"]
            ])
    except IntegrityError:
        if not Booking.objects.filter(reference=reference, showtime=show).exists():
            if set(draft["seats"]).isdisjoint(unavailable_seats(show)):
                raise
            return seat_picker(request, show, draft["seats"], "Some of those seats were just booked. Choose new seats.", 409)

    request.session.pop("booking_draft", None)
    request.session["booking_receipts"] = [*request.session.get("booking_receipts", []), reference]
    return redirect("booking_confirmation", reference=reference)


@require_safe
def confirmation(request, reference):
    if str(reference) not in request.session.get("booking_receipts", []):
        raise Http404
    booking = get_object_or_404(Booking.objects.select_related("showtime__movie"), reference=reference)
    return render(request, "website/booking/confirmation.html", {"booking": booking})
