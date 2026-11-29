from django.urls import path
from . import booking, views

urlpatterns = [
    path("", views.home, name="home"),
    path("movies/", views.movies, name="movies"),
    path("movies/<int:movie_id>/", views.movie_detail, name="movie_detail"),
    path("movies/<int:movie_id>/book/", booking.showtimes, name="movie_showtimes"),
    path("booking/show/<int:showtime_id>/", booking.select_seats, name="booking_seats"),
    path("booking/confirmed/<uuid:reference>/", booking.confirmation, name="booking_confirmation"),
    path("events/", views.events, name="events"),
    path("events/<int:event_id>/", views.event_detail, name="event_detail"),
    path("about/", views.about, name="about"),
    path("login/", views.login_view, name="login"),
    path("signup/", views.signup_view, name="signup"),
    path("logout/", views.logout_view, name="logout"),
]
