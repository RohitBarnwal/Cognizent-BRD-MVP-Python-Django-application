from rest_framework import serializers
from .models import OfferData
from users.models import User # Import User model

class OfferDataSerializer(serializers.ModelSerializer):
    candidate_email = serializers.EmailField(write_only=True, required=False, allow_null=True) # To link existing user by email

    class Meta:
        model = OfferData
        fields = '__all__'
        read_only_fields = ('id', 'ingestion_timestamp', 'created_at', 'updated_at')

    def create(self, validated_data):
        candidate_email = validated_data.pop('candidate_email', None)
        candidate = None
        if candidate_email:
            try:
                candidate = User.objects.get(email=candidate_email)
            except User.DoesNotExist:
                # Log that candidate not found, or create a placeholder user
                pass # For now, allow offer data without immediate candidate link

        offer_data = OfferData.objects.create(candidate=candidate, **validated_data)
        return offer_data

    def validate(self, data):
        # Example validation: ensure required fields are present for C-Hire (AC 1.3)
        required_fields = ['offer_id_c_hire', 'requisition_id', 'offer_date', 'start_date', 'hire_type']
        for field in required_fields:
            if field not in data or not data[field]:
                raise serializers.ValidationError(f"{field} is a required field.")
        return data