from django.db import models
from django.contrib.auth.models import AbstractUser

# Create your models here.
class CustomUser(AbstractUser):
    USER_TYPES= (
        ('customer','Customer'),
        ('admin','Admin')
    )
    user_type= models.CharField(max_length=10,choices=USER_TYPES,default='customer')
    def __str__(self):
        return self.username
