from django.db import models
from django.contrib.auth.models import User
# Create your models here.
class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    ism = models.CharField(max_length=50, blank=True, null=True)
    familya = models.CharField(max_length=50, blank=True, null=True)
    tug_sana = models.DateField(null=True, blank=True)
    foto = models.ImageField(upload_to='profile/', blank=True, null=True)
    nomer = models.CharField(max_length=13, blank=True, null=True)
    bio = models.TextField(null=True, blank=True)
    def __str__(self):
        return self.username