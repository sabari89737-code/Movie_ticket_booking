from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework.decorators import api_view, permission_classes
from rest_framework import status
from django.shortcuts import get_object_or_404
from django.db import transaction

from .models import Seat, Booking
from .serializers import SeatSerializer, BookingSerializer


# 1️⃣ Seat List by Show (AUTH REQUIRED)
class SeatListView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, show_id):
        seats = Seat.objects.filter(show_id=show_id)
        return Response(SeatSerializer(seats, many=True).data)


# 2️⃣ Create Booking
class BookingCreateView(APIView):
    permission_classes = [IsAuthenticated]

    @transaction.atomic
    def post(self, request):
        serializer = BookingSerializer(
            data=request.data,
            context={"request": request}
        )

        if serializer.is_valid():
            booking = serializer.save()
            return Response(
                BookingSerializer(booking).data,
                status=status.HTTP_201_CREATED
            )

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# 3️⃣ My Bookings
class MyBookingsView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        bookings = Booking.objects.filter(user=request.user)
        return Response(BookingSerializer(bookings, many=True).data)


# 4️⃣ Cancel Booking (SEATS WILL FREE CORRECTLY)
@api_view(["POST"])
@permission_classes([IsAuthenticated])
@transaction.atomic
def cancel_booking(request, booking_id):
    booking = get_object_or_404(
        Booking,
        id=booking_id,
        user=request.user,
        is_cancelled=False
    )

    seats = booking.seats.all()

    # FREE SEATS
    Seat.objects.filter(id__in=seats.values_list("id", flat=True))\
        .update(is_booked=False)

    booking.seats.clear()
    booking.is_cancelled = True
    booking.save()

    return Response(
        {"message": "Booking cancelled successfully"},
        status=status.HTTP_200_OK
    )
