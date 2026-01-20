from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
import logging

from .models import PostJoiningDetails
from .serializers import PostJoiningDetailsSerializer

audit_logger = logging.getLogger('audit_logger')

class PostJoiningDetailsRetrieveUpdateView(generics.RetrieveUpdateAPIView):
    serializer_class = PostJoiningDetailsSerializer
    permission_classes = [IsAuthenticated]

    def get_object(self):
        # Ensure only the authenticated user's PostJoiningDetails are returned
        obj, created = PostJoiningDetails.objects.get_or_create(candidate=self.request.user)
        if created:
            audit_logger.info(f"Created new PostJoiningDetails for {self.request.user.email}")
        return obj

    def perform_update(self, serializer):
        serializer.save()
        audit_logger.info(f"PostJoiningDetails updated for {self.request.user.email}")
