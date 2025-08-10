from rest_framework import serializers
from django.contrib.auth.models import User
from .models import OTP, UserProfile, Device
import random
from django.contrib.auth import authenticate

class RegisterSerializer(serializers.ModelSerializer):
    phone = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ('username', 'phone', 'password')
        extra_kwargs = {'password': {'write_only': True}}

    def create(self, validated_data):
        phone = validated_data.pop('phone')
        user = User.objects.create_user(**validated_data)
        UserProfile.objects.create(user=user, phone=phone)
        otp_code = str(random.randint(100000, 999999))
        OTP.objects.create(user=user, code=otp_code)
        print(f"OTP for {user.username}: {otp_code}")  # replace with email/SMS in production
        return user

class VerifyOTPSerializer(serializers.Serializer):
    username = serializers.CharField()
    otp = serializers.CharField()

    def validate(self, data):
        try:
            user = User.objects.get(username=data['username'])
            otp_obj = OTP.objects.get(user=user, code=data['otp'], is_verified=False)
            otp_obj.is_verified = True
            otp_obj.save()
            return data
        except OTP.DoesNotExist:
            raise serializers.ValidationError("Invalid OTP or user.")

class ResendOTPSerializer(serializers.Serializer):
    username = serializers.CharField()

    def validate_username(self, value):
        if not User.objects.filter(username=value).exists():
            raise serializers.ValidationError("User does not exist.")
        return value

class LoginSerializer(serializers.Serializer):
    username_or_phone = serializers.CharField()
    password = serializers.CharField(write_only=True)

    def validate(self, data):
        username_or_phone = data.get('username_or_phone')
        password = data.get('password')

        if '@' in username_or_phone:
            user = authenticate(username=username_or_phone, password=password)
        else:
            try:
                user_profile = UserProfile.objects.get(phone=username_or_phone)
                user = authenticate(username=user_profile.user.username, password=password)
            except UserProfile.DoesNotExist:
                user = None

        if user is None:
            raise serializers.ValidationError("Invalid login credentials.")

        data['user'] = user
        return data

class ForgotPasswordOTPSerializer(serializers.Serializer):
    phone = serializers.CharField()

    def validate_phone(self, value):
        if not UserProfile.objects.filter(phone=value).exists():
            raise serializers.ValidationError("User with this phone number does not exist.")
        return value

class ResetPasswordOTPSerializer(serializers.Serializer):
    phone = serializers.CharField()
    otp = serializers.CharField()
    new_password = serializers.CharField(write_only=True)

    def validate(self, data):
        try:
            user_profile = UserProfile.objects.get(phone=data['phone'])
            otp_obj = OTP.objects.get(user=user_profile.user, code=data['otp'], is_verified=False)
        except (UserProfile.DoesNotExist, OTP.DoesNotExist):
            raise serializers.ValidationError("Invalid phone number or OTP.")

        data['user'] = user_profile.user
        return data

class DeviceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Device
        fields = ('device_token', 'device_type', 'app_version', 'device_id')
