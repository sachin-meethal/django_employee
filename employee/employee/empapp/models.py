from django.db import models

# Create your models here.
class Employee(models.Model):
    name=models.CharField(max_length=100)
    photo = models.ImageField(upload_to='photos/', blank=True, null=True)
    dept=models.CharField(max_length=110)

    def __str__(self):
        return self.name
