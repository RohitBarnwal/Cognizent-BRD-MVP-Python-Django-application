from rest_framework import serializers
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError
from .models import User

class UserRegistrationSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, required=True, validators=[validate_password])
    password2 = serializers.CharField(write_only=True, required=True)

    class Meta:
        model = User
        fields = ('email', 'first_name', 'last_name', 'password', 'password2', 'language_preference', 'role')
        extra_kwargs = {
            'first_name': {'required': True},
            'last_name': {'required': True},
            'language_preference': {'required': False},
            'role': {'required': False},
        }

    def validate(self, attrs):
        if attrs['password'] != attrs['password2']:
            raise serializers.ValidationError({"password": "Password fields didn't match."})
        return attrs

    def create(self, validated_data):
        user = User.objects.create_user(
            email=validated_data['email'],
            username=validated_data['email'],
            first_name=validated_data['first_name'],
            last_name=validated_data['last_name'],
            password=validated_data['password'],
            language_preference=validated_data.get('language_preference', 'en'),
            role=validated_data.get('role', 'candidate')
        )
        return user

class MyTokenObtainPairSerializer(TokenObtainPairSerializer):
    @classmethod
    def get_token(cls, user):
        token = super().get_token(user)

        # Add custom claims
        token['email'] = user.email
        token['first_name'] = user.first_name
        token['last_name'] = user.last_name
        token['role'] = user.role
        token['language_preference'] = user.language_preference
        token['onboarding_status'] = user.onboarding_status
        # ... and so on for any other fields you want to include

        return token

class UserStatusUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ('onboarding_status',)

# Import nested serializers
from offers.serializers import OfferDataSerializer
from forms.serializers import FormSubmissionSerializer

class UserReportSerializer(serializers.ModelSerializer):
    offer_data = OfferDataSerializer(many=True, read_only=True, source='offer_data_set') # Use source if related_name is different from app_label_modelname_set
    form_submissions = FormSubmissionSerializer(many=True, read_only=True) # Assuming related_name is 'form_submissions' as defined

    class Meta:
        model = User
        fields = (
            'id', 'email', 'first_name', 'last_name', 'language_preference',
            'role', 'onboarding_status', 'c_hire_id', 'date_joined', 'last_login',
            'offer_data', 'form_submissions'
        )