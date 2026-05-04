from django.db import models

# Create your models here.

class Job(models.Model):

    title = models.CharField(max_length=200)

    description = models.CharField(max_length=200)

    location = models.CharField(max_length=200)

    experience = models.CharField(max_length=200)

    salary = models.IntegerField()

    
