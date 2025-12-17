from django.db import models
from django.contrib.auth.models import User
# Create your models here.
class Author(models.Model):
    bio = models.TextField(blank=True, null=True)
    def __str__(self):
        return f"{self.bio}"

class BlogPost(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()
    author = models.ForeignKey(Author, on_delete=models.CASCADE)
    created_on = models.DateTimeField(blank=True, null=True)
