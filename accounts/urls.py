from django.urls import path
from .views import RegisterView, VerifyOTPView, ResendOTPView, LoginView, ForgotPasswordOTPView, ResetPasswordOTPView, DeviceRegistrationView
from rest_framework_simplejwt.views import TokenRefreshView

urlpatterns = [
    path('register', RegisterView.as_view(), name='register'),
    path('verify-otp', VerifyOTPView.as_view(), name='verify-otp'),
    path('resend-otp', ResendOTPView.as_view(), name='resend-otp'),
    path('login', LoginView.as_view(), name='login'),
    path('token/refresh', TokenRefreshView.as_view(), name='token-refresh'),
    path('forgot-password', ForgotPasswordOTPView.as_view(), name='forgot-password-otp'),
    path('reset-password', ResetPasswordOTPView.as_view(), name='reset-password-otp'),
    path('device/register', DeviceRegistrationView.as_view(), name='device-register'),
]