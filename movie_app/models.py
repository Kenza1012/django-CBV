from django.db import models

# Create your models here.

class Movie(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    release_year = models.DateField()
    image = models.ImageField(upload_to='movies/')
    new = models.BooleanField(default=False)
    def __str__(self):
        return f"{self.title}"