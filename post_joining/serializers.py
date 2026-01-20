from rest_framework import serializers
from .models import PostJoiningDetails

class PostJoiningDetailsSerializer(serializers.ModelSerializer):
    class Meta:
        model = PostJoiningDetails
        fields = '__all__'
        read_only_fields = ('id', 'candidate', 'created_at', 'updated_at')
