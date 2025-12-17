from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, UpdateView, DeleteView

from blogapp.forms import BlogForm
from .models import BlogPost
# Create your views here.
class BlogView(ListView):
    model = BlogPost
    template_name = 'posts/blogView.html'
    context_object_name = 'posts'

class BlogCreateView(CreateView):
     model = BlogPost
     template_name = 'posts/blogCreate.html'
     fields = ['title', 'content', 'author', 'created_on']
     success_url = reverse_lazy('Posts:listhtml')

class BlogUpdateView(UpdateView):
    model = BlogPost
    template_name = 'posts/blogUpdate.html'
    fields = ['title', 'content', 'author']
    pk_url_kwarg = 'pk'
    success_url = reverse_lazy('Posts:listhtml')

class BlogDeleteView(DeleteView):
    model = BlogPost
    pk_url_kwarg = 'pk'
    template_name = 'posts/blogDelete.html'
    success_url = reverse_lazy('Posts:listhtml')
class BlogCreateWithFormsView(CreateView):
    model = BlogPost
    template_name = 'posts/blogCreateWithForms.html'
    form_class = BlogForm
    success_url = reverse_lazy('Posts:listhtml')

