from django.urls import path

from .views import controleform, controleform2, controleform3

urlpatterns = [
path('form1/', controleform, name='form1'),
path('form2/', controleform2, name='form2'),
path('form3/', controleform3, name='form3'),
]