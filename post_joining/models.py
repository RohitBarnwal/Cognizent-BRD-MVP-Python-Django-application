from django.db import models
import uuid
from django.conf import settings

class PostJoiningDetails(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    candidate = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='post_joining_details'
    )
    # Fields related to FR62-FR65
    bank_name = models.CharField(max_length=100, blank=True, null=True)
    account_number = models.CharField(max_length=100, blank=True, null=True)
    benefits_enrolled = models.BooleanField(default=False)
    compliance_training_completed = models.BooleanField(default=False)
    it_asset_confirmed = models.BooleanField(default=False)
    buddy_assigned = models.BooleanField(default=False) # FR66

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name_plural = "Post Joining Details"

    def __str__(self):
        return f"Post-Joining Details for {self.candidate.email}"
