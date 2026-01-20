from django.db import models
import uuid
from django.conf import settings
from django.db.models import JSONField # JSONField for data_payload

class FormSubmission(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    candidate = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='form_submissions'
    )
    FORM_TYPE_CHOICES = [
        ('PrivacyNotice', 'Global Associate Privacy Notice'),
        ('InsiderTrading', 'Statement of Company Policy on Insider Trading'),
        ('CompanyProperty', 'Company Property Attestation'),
        ('EquipmentRequest', 'Equipment Request Form'),
        ('PersonalDetails', 'Personal Details Form'),
        ('NewHireTemplate', 'New Hire Template'),
        ('Beneficiarios', 'Beneficiarios Form'),
        ('INFONAVIT', 'INFONAVIT Form'),
        ('DocumentUpload', 'Document Upload Form'),
    ]
    form_type = models.CharField(max_length=100, choices=FORM_TYPE_CHOICES)

    STATUS_CHOICES = [
        ('yet_to_start', 'Yet to start'),
        ('pending', 'Pending'),
        ('completed', 'Completed'),
    ]
    status = models.CharField(max_length=50, choices=STATUS_CHOICES, default='yet_to_start')

    submission_date = models.DateTimeField(null=True, blank=True)

    ESIGNATURE_STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('signed', 'Signed'),
        ('verified', 'Verified'),
    ]
    e_signature_status = models.CharField(max_length=50, choices=ESIGNATURE_STATUS_CHOICES, default='pending')

    pdf_link_e_storage = models.URLField(max_length=500, null=True, blank=True)
    data_payload = JSONField(null=True, blank=True) # Encrypted form data

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        unique_together = ('candidate', 'form_type')
        verbose_name_plural = "Form Submissions"
        ordering = ['form_type']

    def __str__(self):
        return f"{self.form_type} by {self.candidate.email} - {self.status}"
