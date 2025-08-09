from django.contrib.auth.models import AbstractUser
from django.db import models

def default_profile_picture():
    return "default.jpg"

class CustomUser(AbstractUser):
    phone_number = models.CharField(max_length=15, blank=True)
    profile_picture = models.ImageField(upload_to='profile_pictures/', default=default_profile_picture)



