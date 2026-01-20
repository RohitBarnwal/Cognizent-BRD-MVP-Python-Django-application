from rest_framework import permissions

class IsHRSSOrRCUser(permissions.BasePermission):
    """
    Custom permission to only allow HRSS or RC users to access certain views.
    """
    def has_permission(self, request, view):
        if request.user and request.user.is_authenticated:
            return request.user.role in ['hrss', 'rc', 'admin'] # Admin also has access
        return False
