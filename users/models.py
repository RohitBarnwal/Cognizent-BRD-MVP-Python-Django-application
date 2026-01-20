from django.contrib.auth.models import AbstractUser
from django.db import models
import uuid

class User(AbstractUser):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    email = models.EmailField(unique=True, null=False, blank=False)
    language_preference = models.CharField(
        max_length=10,
        default='en',
        choices=[('en', 'English'), ('es', 'Spanish')]
    )
    ROLE_CHOICES = [
        ('candidate', 'Candidate'),
        ('hrss', 'HRSS'),
        ('rc', 'RC'),
        ('admin', 'Admin'),
    ]
    role = models.CharField(
        max_length=50,
        choices=ROLE_CHOICES,
        default='candidate'
    )
    ONBOARDING_STATUS_CHOICES = [
        ('pending_registration', 'Pending Registration'),
        ('in_progress', 'In Progress'),
        ('completed', 'Completed'),
        ('offer_cancelled', 'Offer Cancelled'),
        ('rejected', 'Rejected'),
        ('declined', 'Declined'),
        ('rescinded', 'Rescinded'),
    ]
    onboarding_status = models.CharField(
        max_length=50,
        choices=ONBOARDING_STATUS_CHOICES,
        default='pending_registration'
    )
    c_hire_id = models.CharField(max_length=100, unique=True, null=True, blank=True)

    # Set USERNAME_FIELD to 'email' for authentication
    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['first_name', 'last_name'] # Remove 'email' from REQUIRED_FIELDS

    def __str__(self):
        return self.email