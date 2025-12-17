from django.db import models

# Create your models here.
class Contact(models.Model):
    firstname=models.CharField()
    lastname=models.CharField(max_length=200)
    email=models.EmailField()
    message=models.TextField()


