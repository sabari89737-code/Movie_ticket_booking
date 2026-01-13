from rest_framework import serializers
from .models import Booking, Seat


class SeatSerializer(serializers.ModelSerializer):
    class Meta:
        model = Seat
        fields = "__all__"


class BookingSerializer(serializers.ModelSerializer):
    seats = SeatSerializer(many=True, read_only=True)
    seat_ids = serializers.ListField(
        child=serializers.IntegerField(),
        write_only=True,
        required=True
    )

    class Meta:
        model = Booking
        fields = [
            "id",
            "show",
            "seat_ids",
            "seats",
            "total_price",
            "booked_at",
            "is_cancelled",
        ]
        read_only_fields = ["seats", "booked_at", "is_cancelled"]

    def create(self, validated_data):
        request = self.context["request"]
        user = request.user

        seat_ids = validated_data.pop("seat_ids")
        show = validated_data["show"]

        seats = Seat.objects.filter(
            id__in=seat_ids,
            show=show,
            is_booked=False
        )

        if seats.count() != len(seat_ids):
            raise serializers.ValidationError("Some seats already booked")

        seats.update(is_booked=True)

        booking = Booking.objects.create(
            user=user,
            show=show,
            total_price=validated_data["total_price"]
        )

        booking.seats.set(seats)
        return booking
