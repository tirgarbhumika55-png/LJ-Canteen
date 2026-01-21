from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    status = models.CharField(max_length=12, unique=True)  # Existing custom field
    image = models.ImageField(upload_to='profile_images/', null=True, blank=True)  # Existing custom field
    date_of_birth = models.DateField(null=True, blank=True)  # New column

    USERNAME_FIELD = 'status'  # Custom identifier field
    REQUIRED_FIELDS = ['email']  # Mandatory fields

    def __str__(self):
        return self.status

class User(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(max_length=20)
    password = models.CharField(max_length=20)
    

class User_info(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(max_length=100)
    password = models.CharField(max_length=20)
    DP = models.ImageField(upload_to='images/',blank="TRUE",null='false')
    date = models.DateTimeField()



class FOOD(models.Model):
    name = models.CharField(max_length=100)
    price = models.IntegerField()
    FOOD_code = models.TextField()
    image = models.ImageField(upload_to='images/',blank="FALSH",null='false')
    description = models.TextField()
    discont = models.TextField()
    brand = models.TextField()
    date = models.DateTimeField()
    QR = models.ImageField(upload_to='images/',null='TRUE')
    