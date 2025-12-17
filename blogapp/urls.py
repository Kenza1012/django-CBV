from django.urls import path

from blogapp.views import BlogView, BlogCreateView, BlogUpdateView, BlogDeleteView, BlogCreateWithFormsView
app_name = 'Posts'
urlpatterns = [
    path('', BlogView.as_view(), name='listhtml'),
    path('create/', BlogCreateView.as_view(), name='createhtml'),
    path('update/<int:pk>/', BlogUpdateView.as_view(), name='updatehtml'),
    path('delete/<int:pk>/', BlogDeleteView.as_view(), name='deletehtml'),
    path('createwithforms/', BlogCreateWithFormsView.as_view(), name='createwithformshtml'),
]