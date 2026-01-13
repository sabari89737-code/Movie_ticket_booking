from rest_framework_simplejwt.views import TokenObtainPairView
from rest_framework.permissions import AllowAny
from .serializers import RegisterSerializer
from rest_framework import generics


# -------- REGISTER --------
class RegisterView(generics.CreateAPIView):
    serializer_class = RegisterSerializer
    permission_classes = [AllowAny]


# -------- LOGIN (JWT) --------
class LoginView(TokenObtainPairView):
    permission_classes = [AllowAny]
