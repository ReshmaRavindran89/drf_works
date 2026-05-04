from django.db import models

# django->contrib->auth->models   [AbstractBaseUser,AbstractUser,User]

from django.contrib.auth.models import User

class Task(models.Model):

    STATUS_CHOICES = (

        ("pending", "Pending"),
        ("in_progress", "In Progress"),
        ("completed", "Completed"),
    )

    title = models.CharField(max_length=200)

    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="pending")

    created_at = models.DateTimeField(auto_now_add=True)

    owner = models.ForeignKey(User, on_delete=models.CASCADE)

    def __str__(self):
        return self.title
    
