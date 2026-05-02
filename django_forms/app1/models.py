from django.db import models

# Create your models here.
class StudentTable(models.Model):
    Sid=models.IntegerField()
    name=models.CharField()
    email=models.EmailField()
    marks=models.IntegerField()
    phonenumber=models.IntegerField()
