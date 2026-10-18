from django.db import models

# Create your models here.
class Customer(models.Model):
    name = models.CharField(max_length=30)
    email = models.EmailField(unique=True)
    phone_number = models.CharField(max_length=10,unique=True)
    address = models.TextField(max_length=100)
    city = models.CharField(max_length=15)
    pin_code = models.CharField(max_length=10)
    password=models.CharField(max_length=128)

    def __str__(self):
        return f"{self.name}"