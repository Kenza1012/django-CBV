from django.urls import path

from authapp.views import SignUpView, Home, Profile
from django.contrib.auth.views import LoginView, LogoutView, PasswordChangeView, PasswordChangeDoneView

urlpatterns = [
    path('', SignUpView.as_view(), name='signup'),
    path('profile/', Profile.as_view(), name='profile'),
    path('login/', LoginView.as_view(template_name='registration/login.html'), name='login'),
    path('logout', LogoutView.as_view(), name='logout'),
    path('change-password/', PasswordChangeView.as_view(template_name='registration/change_password.html'), name='change_password'),
    path('change-password-done/', PasswordChangeDoneView.as_view(template_name='registration/change_password_done.html'), name='change_password_done'),
    path('home/', Home.as_view(), name='home'),
    ]