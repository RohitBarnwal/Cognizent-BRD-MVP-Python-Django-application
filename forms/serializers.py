from rest_framework import serializers
from .models import FormSubmission
from django.utils import timezone # Added missing import

class FormSubmissionSerializer(serializers.ModelSerializer):
    class Meta:
        model = FormSubmission
        fields = '__all__'
        read_only_fields = ('id', 'candidate', 'created_at', 'updated_at', 'submission_date') # candidate will be set by view

    def create(self, validated_data):
        # Automatically set submission_date on creation if not provided
        if not validated_data.get('submission_date'):
            validated_data['submission_date'] = timezone.now()
        return super().create(validated_data)

    def update(self, instance, validated_data):
        # Automatically update submission_date on update
        validated_data['submission_date'] = timezone.now()
        return super().update(instance, validated_data)

