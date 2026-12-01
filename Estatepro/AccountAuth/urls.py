from django.urls import path
from .views import SignupView,LoginView,ForgetPasswordRequestAPIView,OTPVerificationAPIView,PasswordResetAPIView,LogoutView,ListSignUp



    #we use as_view() because the class is a genericAPIView that uses generics.genericAPIView
urlpatterns = [
    path('list-user/', ListSignUp.as_view(), name='list-user'),
    path('signup-user/', SignupView.as_view(), name='signup-user'),
    path('login-user/', LoginView.as_view(), name= 'login-user'),
    path('forget-password/',ForgetPasswordRequestAPIView.as_view(), name= 'forget-password'),
    path('verify-otp/',OTPVerificationAPIView.as_view(), name= 'verify-otp'),
    path('reset-password/',PasswordResetAPIView.as_view(), name= 'reset-password'),
    path('logout-user/',LogoutView.as_view(), name= 'Logout-user'),
]