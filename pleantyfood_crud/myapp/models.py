from django.db import models

# Create your models here.

class FoodShare(models.Model):

    STATUS_CHOICES = (
        ("available", "Available"),
        ("collected", "Collected"),
        ("expired", "Expired"),
    )

    title = models.CharField(max_length=200)  # Example: "Wedding Food - Veg Meals"
    description = models.TextField()
    quantity = models.CharField(max_length=100)  # Example: "50 plates"
    food_type = models.CharField(max_length=50)  # veg / non-veg
    prepared_for = models.CharField(max_length=100)  # wedding, party, event
    location = models.CharField(max_length=255)
    contact_phone = models.CharField(max_length=15)
    available_until = models.DateTimeField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="available")
    created_at = models.DateTimeField(auto_now_add=True)
    
