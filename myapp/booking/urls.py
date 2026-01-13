from django.urls import path
from .views import (
    SeatListView,
    BookingCreateView,
    MyBookingsView,
    cancel_booking
)

urlpatterns = [
    path("seats/<int:show_id>/", SeatListView.as_view()),
    path("create/", BookingCreateView.as_view()),
    path("my-bookings/", MyBookingsView.as_view()),
    path("cancel/<int:booking_id>/", cancel_booking),
]
