from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.permissions import IsAdminUser
from users.permissions import IsHRSSOrRCUser # Import custom permission
import logging

from .serializers import OfferDataSerializer

audit_logger = logging.getLogger('audit_logger')

class OfferDataIngestionView(APIView):
    permission_classes = [IsHRSSOrRCUser] # Changed from IsAdminUser

    def post(self, request):
        serializer = OfferDataSerializer(data=request.data)
        if serializer.is_valid():
            offer_data = serializer.save()
            audit_logger.info(f"Offer data ingested: {offer_data.offer_id_c_hire} by {request.user.email}")
            return Response({"message": "Offer data ingested successfully.", "offer_id": offer_data.id}, status=status.HTTP_201_CREATED)
        audit_logger.warning(f"Failed to ingest offer data by {request.user.email}. Errors: {serializer.errors}")
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

