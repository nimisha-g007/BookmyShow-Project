from datetime import timedelta

from django.test import Client, TestCase
from django.urls import reverse
from django.utils import timezone

from website.models import BookedSeat, Booking, Movie, Showtime


class BookingFlowTests(TestCase):
    def setUp(self):
        movie = Movie.objects.create(
            title="Jawan", genre="Action", language="Hindi", duration=169,
            release_date=timezone.localdate(),
        )
        self.show = Showtime.objects.create(
            movie=movie, cinema="CineBook Central",
            starts_at=timezone.now() + timedelta(days=1), price=240,
        )
        self.showtimes = reverse("movie_showtimes", args=[movie.pk])
        self.seats = reverse("booking_seats", args=[self.show.pk])

    def review(self, client, seats):
        response = client.post(self.seats, {"step": "review", "seats": seats})
        self.assertContains(response, f"₹{len(seats) * self.show.price}")
        return response.context["draft"]["reference"]

    def test_confirmation_reserves_seats_and_is_private_to_session(self):
        self.assertContains(self.client.get(self.showtimes), self.seats)
        reference = self.review(self.client, ["A1", "A2"])
        payload = {"step": "confirm", "reference": reference}

        response = self.client.post(self.seats, payload)
        receipt = reverse("booking_confirmation", args=[reference])
        self.assertRedirects(response, receipt)
        self.assertContains(self.client.get(receipt), "Demo booking confirmed")
        self.assertEqual(Client().get(receipt).status_code, 404)
        self.assertEqual(Booking.objects.get().total, 480)
        self.assertRedirects(self.client.post(self.seats, payload), receipt)
        self.assertEqual(Booking.objects.count(), 1)
        self.assertEqual(list(BookedSeat.objects.values_list("label", flat=True)), ["A1", "A2"])

    def test_conflicting_confirmation_rolls_back_the_entire_reservation(self):
        other = Client()
        first = self.review(self.client, ["A2"])
        second = self.review(other, ["A1", "A2"])

        self.assertEqual(self.client.post(self.seats, {"step": "confirm", "reference": first}).status_code, 302)
        response = other.post(self.seats, {"step": "confirm", "reference": second})
        self.assertContains(response, "Some of those seats were just booked", status_code=409)
        self.assertContains(response, "disabled data-booked", count=1, status_code=409)
        self.assertEqual(Booking.objects.count(), 1)
        self.assertEqual(list(BookedSeat.objects.values_list("label", flat=True)), ["A2"])

    def test_invalid_seat_and_expired_show_are_rejected(self):
        response = self.client.post(self.seats, {"step": "review", "seats": ["Z9"]})
        self.assertEqual(response.status_code, 400)
        self.assertFalse(Booking.objects.exists())
        self.show.starts_at = timezone.now() - timedelta(minutes=1)
        self.show.save(update_fields=["starts_at"])
        self.assertRedirects(self.client.get(self.seats), self.showtimes)
