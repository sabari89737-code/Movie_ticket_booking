import razorpay
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from django.conf import settings
from .models import Payment
from booking.models import Booking

# Razorpay client (use environment variables in production)
razorpay_client = razorpay.Client(
    auth=("YOUR_RAZORPAY_KEY_ID", "YOUR_RAZORPAY_KEY_SECRET")
)

# -------- CREATE ORDER --------
class CreateOrderView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        amount = request.data.get("amount")
        booking_id = request.data.get("booking_id")

        booking = Booking.objects.get(id=booking_id, user=request.user)

        order_data = {
            "amount": int(float(amount) * 100),  # amount in paise
            "currency": "INR",
            "payment_capture": 1,
        }

        order = razorpay_client.order.create(order_data)

        # Save payment object
        payment = Payment.objects.create(
            booking=booking,
            user=request.user,
            amount=amount,
            order_id=order["id"],
            status="PENDING"
        )

        return Response({
            "order_id": order["id"],
            "amount": amount,
            "booking_id": booking_id,
            "payment_db_id": payment.id
        })


# -------- VERIFY PAYMENT --------
class VerifyPaymentView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        payment_id = request.data.get("payment_id")
        order_id = request.data.get("order_id")
        signature = request.data.get("signature")
        payment_db_id = request.data.get("payment_db_id")

        payment = Payment.objects.get(id=payment_db_id)

        # Razorpay verification
        data = {
            "razorpay_order_id": order_id,
            "razorpay_payment_id": payment_id,
            "razorpay_signature": signature,
        }

        try:
            razorpay_client.utility.verify_payment_signature(data)
            payment.status = "SUCCESS"
        except:
            payment.status = "FAILED"

        payment.payment_id = payment_id
        payment.signature = signature
        payment.save()

        return Response({"status": payment.status})
