import logging # Import logging module
from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework import generics # Import generics
from rest_framework.permissions import IsAdminUser, AllowAny # Keep IsAdminUser for OfferDataIngestionView
from .permissions import IsHRSSOrRCUser # Import custom permission
from rest_framework_simplejwt.views import TokenObtainPairView

from .serializers import ( # Import all serializers
    UserRegistrationSerializer,
    MyTokenObtainPairSerializer,
    UserStatusUpdateSerializer,
    UserReportSerializer,
)
from .models import User # Import User model

audit_logger = logging.getLogger('audit_logger') # Get audit logger instance

class UserRegistrationView(APIView):
    permission_classes = [AllowAny]
    def post(self, request):
        serializer = UserRegistrationSerializer(data=request.data)
        if serializer.is_valid():
            user = serializer.save()
            audit_logger.info(f"User registered: {user.email} with role {user.role}") # Log registration
            return Response({"message": "User registered successfully."}, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class MyTokenObtainPairView(TokenObtainPairView):
    serializer_class = MyTokenObtainPairSerializer

class UserStatusUpdateView(APIView):
    permission_classes = [IsHRSSOrRCUser] # Changed from IsAdminUser

    def patch(self, request, pk): # Use PATCH for partial updates
        try:
            user = User.objects.get(pk=pk)
        except User.DoesNotExist:
            return Response({"detail": "User not found."}, status=status.HTTP_404_NOT_FOUND)

        serializer = UserStatusUpdateSerializer(user, data=request.data, partial=True) # partial=True for PATCH
        if serializer.is_valid():
            serializer.save()
            audit_logger.info(f"User status updated for {user.email} by {request.user.email} to {user.onboarding_status}") # Log status update
            return Response({"message": "User status updated successfully."}, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class UserReportListView(generics.ListAPIView):
    queryset = User.objects.all().prefetch_related('offer_data', 'form_submissions') # Prefetch related data for efficiency
    serializer_class = UserReportSerializer
    permission_classes = [IsHRSSOrRCUser] # Changed from IsAdminUser