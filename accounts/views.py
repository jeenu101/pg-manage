from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .serializers import RegisterSerializer, VerifyOTPSerializer, ResendOTPSerializer, LoginSerializer, ForgotPasswordOTPSerializer, ResetPasswordOTPSerializer, DeviceSerializer
import random
from .models import User, OTP, Device
from rest_framework.authtoken.models import Token
from .models import UserProfile
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework.permissions import IsAuthenticated

class RegisterView(APIView):
    def post(self, request):
        serializer = RegisterSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({"message": "User registered. OTP sent."}, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class VerifyOTPView(APIView):
    def post(self, request):
        serializer = VerifyOTPSerializer(data=request.data)
        if serializer.is_valid():
            return Response({"message": "OTP verified successfully."}, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class ResendOTPView(APIView):
    def post(self, request):
        serializer = ResendOTPSerializer(data=request.data)
        if serializer.is_valid():
            user = User.objects.get(username=serializer.validated_data['username'])
            otp_code = str(random.randint(100000, 999999))
            otp, created = OTP.objects.update_or_create(user=user, defaults={'code': otp_code, 'is_verified': False})
            print(f"New OTP for {user.username}: {otp_code}")  # replace with email/SMS in production
            return Response({"message": "OTP resent."}, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class LoginView(APIView):
    def post(self, request):
        serializer = LoginSerializer(data=request.data)
        if serializer.is_valid():
            user = serializer.validated_data['user']
            refresh = RefreshToken.for_user(user)
            user_profile = UserProfile.objects.get(user=user)
            user_info = {
                "user_id": user.id,
                "username": user.username,
                "phone": user_profile.phone,
                "account_status": "active" if user.is_active else "inactive",
                "access_token": str(refresh.access_token),
                "refresh_token": str(refresh),
                "token_expiry": refresh.access_token.payload['exp']
            }
            return Response(user_info, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class ForgotPasswordOTPView(APIView):
    def post(self, request):
        serializer = ForgotPasswordOTPSerializer(data=request.data)
        if serializer.is_valid():
            user_profile = UserProfile.objects.get(phone=serializer.validated_data['phone'])
            otp_code = str(random.randint(100000, 999999))
            otp, created = OTP.objects.update_or_create(user=user_profile.user, defaults={'code': otp_code, 'is_verified': False})
            print(f"OTP for password reset: {otp_code}")  # replace with SMS sending logic
            return Response({"message": "OTP sent for password reset."}, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class ResetPasswordOTPView(APIView):
    def post(self, request):
        serializer = ResetPasswordOTPSerializer(data=request.data)
        if serializer.is_valid():
            user = serializer.validated_data['user']
            user.set_password(serializer.validated_data['new_password'])
            user.save()
            otp_obj = OTP.objects.get(user=user, code=serializer.validated_data['otp'])
            otp_obj.is_verified = True
            otp_obj.save()
            return Response({"message": "Password has been reset."}, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class DeviceRegistrationView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        serializer = DeviceSerializer(data=request.data)
        if serializer.is_valid():
            Device.objects.update_or_create(
                user=request.user,
                device_id=serializer.validated_data['device_id'],
                defaults={
                    'device_token': serializer.validated_data['device_token'],
                    'device_type': serializer.validated_data['device_type'],
                    'app_version': serializer.validated_data['app_version'],
                }
            )
            return Response({"message": "Device registered successfully."}, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
