from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework.exceptions import PermissionDenied
import logging

from .models import FormSubmission
from .serializers import FormSubmissionSerializer
from users.models import User

audit_logger = logging.getLogger('audit_logger')

class FormSubmissionListCreateView(generics.ListCreateAPIView):
    serializer_class = FormSubmissionSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        # Return only forms belonging to the authenticated user
        return FormSubmission.objects.filter(candidate=self.request.user).order_by('form_type')

    def perform_create(self, serializer):
        # Automatically set the candidate to the authenticated user
        if serializer.is_valid():
            try:
                # Ensure a candidate can only create one of each form_type
                existing_form = FormSubmission.objects.get(
                    candidate=self.request.user,
                    form_type=serializer.validated_data['form_type']
                )
                raise serializers.ValidationError(f"Form of type '{serializer.validated_data['form_type']}' already exists for this candidate.")
            except FormSubmission.DoesNotExist:
                serializer.save(candidate=self.request.user)
                audit_logger.info(f"Form created: {serializer.validated_data['form_type']} by {self.request.user.email}")
        else:
            audit_logger.warning(f"Failed to create form for {self.request.user.email}. Errors: {serializer.errors}")

class FormSubmissionRetrieveUpdateDestroyView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = FormSubmissionSerializer
    permission_classes = [IsAuthenticated]
    lookup_field = 'pk' # Use PK (UUID) for lookup

    def get_queryset(self):
        # Ensure only forms belonging to the authenticated user can be accessed
        return FormSubmission.objects.filter(candidate=self.request.user)

    def perform_update(self, serializer):
        # Ensure that form_type cannot be changed during update
        if 'form_type' in serializer.validated_data and serializer.instance.form_type != serializer.validated_data['form_type']:
            raise serializers.ValidationError({"form_type": "Form type cannot be changed."})
        
        serializer.save()
        audit_logger.info(f"Form updated: {serializer.instance.form_type} by {self.request.user.email}")

    def perform_destroy(self, instance):
        # Example: Prevent deletion of 'completed' forms
        if instance.status == 'completed':
            raise PermissionDenied("Completed forms cannot be deleted.")
        audit_logger.info(f"Form deleted: {instance.form_type} by {self.request.user.email}")
        instance.delete()
