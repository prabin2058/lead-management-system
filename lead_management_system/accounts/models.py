from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    ROLE_CHOICES = [
        ("admin", "Admin"),
        ("sales_manager", "Sales Manager"),
        ("sales_executive", "Sales Executive"),
    ]
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default="sales_executive")
    phone = models.CharField(max_length=20, blank=True)
