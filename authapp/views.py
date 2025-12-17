from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic import CreateView , TemplateView
from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from django.contrib.auth.forms import UserCreationForm
# Create your views here.
class SignUpView(CreateView):
    template_name = 'registration/signup.html'
    form_class = UserCreationForm
    success_url = reverse_lazy('login')
class Home(TemplateView):
    template_name = 'home.html'


class Profile(PermissionRequiredMixin, LoginRequiredMixin, TemplateView):
    template_name = 'profile.html'
    permission_required = 'auth.view_user'



