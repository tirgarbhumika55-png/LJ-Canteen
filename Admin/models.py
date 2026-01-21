from django.db import models


# Create your models here.
class ADMIN_table(models.Model):
    ADMIN_name = models.CharField(max_length=100)
    ADMIN_email = models.EmailField(max_length=100)
    ADMIN_password = models.CharField(max_length=20)
    date = models.DateTimeField()

    
class File(models.Model):
    file = models.FileField(upload_to='files')