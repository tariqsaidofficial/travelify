"""
Accounts Permissions - Custom permission classes for user roles and ownership
"""
from rest_framework.permissions import BasePermission, IsAuthenticated
from django.contrib.auth import get_user_model

User = get_user_model()


class IsOwner(BasePermission):
    """
    Permission to check if user is the owner of the object
    """
    
    def has_object_permission(self, request, view, obj):
        """
        Check if the user is the owner of the object
        """
        # Check if object has a user field
        if hasattr(obj, 'user'):
            return obj.user == request.user
        
        # Check if object is the user itself
        if isinstance(obj, User):
            return obj == request.user
        
        # Check if object has an owner field
        if hasattr(obj, 'owner'):
            return obj.owner == request.user
        
        return False


class IsVerified(BasePermission):
    """
    Permission to check if user email is verified
    """
    
    def has_permission(self, request, view):
        """
        Check if user is authenticated and verified
        """
        return (
            request.user and
            request.user.is_authenticated and
            request.user.is_verified
        )


class IsAdmin(BasePermission):
    """
    Permission to check if user has admin role
    """
    
    def has_permission(self, request, view):
        """
        Check if user is authenticated and has admin role
        """
        return (
            request.user and
            request.user.is_authenticated and
            request.user.role in [User.Role.ADMIN, User.Role.SUPER_ADMIN]
        )


class IsSuperAdmin(BasePermission):
    """
    Permission to check if user has super admin role
    """
    
    def has_permission(self, request, view):
        """
        Check if user is authenticated and has super admin role
        """
        return (
            request.user and
            request.user.is_authenticated and
            request.user.role == User.Role.SUPER_ADMIN
        )


class IsHotelOwner(BasePermission):
    """
    Permission to check if user has hotel owner role
    """
    
    def has_permission(self, request, view):
        """
        Check if user is authenticated and has hotel owner role
        """
        return (
            request.user and
            request.user.is_authenticated and
            request.user.role == User.Role.HOTEL_OWNER
        )


class IsSeller(BasePermission):
    """
    Permission to check if user has seller role
    """
    
    def has_permission(self, request, view):
        """
        Check if user is authenticated and has seller role
        """
        return (
            request.user and
            request.user.is_authenticated and
            request.user.role == User.Role.SELLER
        )


class IsOwnerOrReadOnly(BasePermission):
    """
    Permission to allow owners to edit, others to read only
    """
    
    def has_permission(self, request, view):
        """
        Allow read permissions for any request
        """
        return request.user and request.user.is_authenticated
    
    def has_object_permission(self, request, view, obj):
        """
        Read permissions for any request,
        Write permissions only to the owner
        """
        # Read permissions for any authenticated user
        if request.method in ['GET', 'HEAD', 'OPTIONS']:
            return True
        
        # Write permissions only to the owner
        return IsOwner().has_object_permission(request, view, obj)


class IsAdminOrOwner(BasePermission):
    """
    Permission to allow admins or owners to access
    """
    
    def has_permission(self, request, view):
        """
        Check if user is authenticated
        """
        return request.user and request.user.is_authenticated
    
    def has_object_permission(self, request, view, obj):
        """
        Allow access to admins or owners
        """
        # Admin users have full access
        if IsAdmin().has_permission(request, view):
            return True
        
        # Owners have access to their own objects
        return IsOwner().has_object_permission(request, view, obj)


class IsVerifiedUser(BasePermission):
    """
    Permission to check if user is verified and active
    """
    
    def has_permission(self, request, view):
        """
        Check if user is authenticated, active, and verified
        """
        return (
            request.user and
            request.user.is_authenticated and
            request.user.is_active and
            request.user.is_verified
        )


class CanManageUsers(BasePermission):
    """
    Permission for user management operations
    """
    
    def has_permission(self, request, view):
        """
        Check if user can manage other users
        """
        return (
            request.user and
            request.user.is_authenticated and
            request.user.role in [User.Role.ADMIN, User.Role.SUPER_ADMIN]
        )
