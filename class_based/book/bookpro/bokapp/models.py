from django.db import models
from django.urls import reverse

# Create your models here.
class Book(models.Model):
    title=models.CharField(max_length=100)
    auther=models.CharField(max_length=100)
    price=models.DecimalField(max_digits=6,decimal_places=2)
    published_date=models.DateField()

    def __str__(self):
        return self.title
    
    def get_absolute_url(self):
        return reverse('book-detail',kwargs={'pk':self.pk})


