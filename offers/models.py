from django.db import models
import uuid
from django.conf import settings # Import settings to reference AUTH_USER_MODEL

class OfferData(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    candidate = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='offer_data',
        null=True # Making it nullable for now, as candidate might not exist at ingestion
    )
    offer_id_c_hire = models.CharField(max_length=100, unique=True, null=False, blank=False)
    requisition_id = models.CharField(max_length=100, null=False, blank=False)
    
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('accepted', 'Accepted'),
        ('rejected', 'Rejected'),
        ('declined', 'Declined'),
        ('rescinded', 'Rescinded'),
    ]
    status = models.CharField(max_length=50, choices=STATUS_CHOICES, default='pending')
    
    offer_date = models.DateField()
    start_date = models.DateField()
    hire_type = models.CharField(max_length=100)
    ingestion_timestamp = models.DateTimeField(auto_now_add=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name_plural = "Offer Data"
        ordering = ['-ingestion_timestamp']

    def __str__(self):
        return f"Offer {self.offer_id_c_hire} for {self.candidate.email if self.candidate else 'N/A'}"
