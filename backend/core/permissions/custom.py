"""
Core Custom Permissions - Role-based and object-level permissions
"""
from rest_framework import permissions
from django.contrib.auth import get_user_model

User = get_user_model()


class IsAdminUser(permissions.BasePermission):
    """
    Permission to only allow admin users to access the view
    """
    def has_permission(self, request, view):
        return (
            request.user and
            request.user.is_authenticated and
            request.user.is_admin_user()
        )


class IsHotelOwner(permissions.BasePermission):
    """
    Permission to only allow hotel owners to access the view
    """
    def has_permission(self, request, view):
        return (
            request.user and
            request.user.is_authenticated and
            request.user.is_hotel_owner()
        )


class IsSeller(permissions.BasePermission):
    """
    Permission to only allow sellers to access the view
    """
    def has_permission(self, request, view):
        return (
            request.user and
            request.user.is_authenticated and
            request.user.is_seller()
        )


class IsVerifiedUser(permissions.BasePermission):
    """
    Permission to only allow verified users to access the view
    """
    def has_permission(self, request, view):
        return (
            request.user and
            request.user.is_authenticated and
            request.user.is_verified
        )


class IsOwnerOrReadOnly(permissions.BasePermission):
    """
    Object-level permission to only allow owners of an object to edit it.
    Assumes the model instance has an `owner` attribute.
    """
    def has_object_permission(self, request, view, obj):
        # Read permissions are allowed for any request,
        # so we'll always allow GET, HEAD or OPTIONS requests.
        if request.method in permissions.SAFE_METHODS:
            return True

        # Instance must have an attribute named `owner`.
        return obj.owner == request.user


class IsBookingOwner(permissions.BasePermission):
    """
    Permission to only allow booking owners to access their bookings
    """
    def has_object_permission(self, request, view, obj):
        # Check if the user is the owner of the booking
        return obj.user == request.user


class IsHotelOwnerOrReadOnly(permissions.BasePermission):
    """
    Permission to allow hotel owners to manage their hotels, others can only read
    """
    def has_object_permission(self, request, view, obj):
        # Read permissions are allowed for any request
        if request.method in permissions.SAFE_METHODS:
            return True

        # Write permissions are only allowed to the hotel owner
        return (
            request.user.is_authenticated and
            hasattr(obj, 'owner') and
            obj.owner == request.user
        )


class IsProductOwnerOrReadOnly(permissions.BasePermission):
    """
    Permission to allow product sellers to manage their products, others can only read
    """
    def has_object_permission(self, request, view, obj):
        # Read permissions are allowed for any request
        if request.method in permissions.SAFE_METHODS:
            return True

        # Write permissions are only allowed to the product seller
        return (
            request.user.is_authenticated and
            hasattr(obj, 'seller') and
            obj.seller == request.user
        )


class IsAdminOrOwner(permissions.BasePermission):
    """
    Permission to allow admin users or object owners to access
    """
    def has_object_permission(self, request, view, obj):
        # Admin users have full access
        if request.user.is_admin_user():
            return True

        # Object owners have access
        if hasattr(obj, 'user'):
            return obj.user == request.user
        elif hasattr(obj, 'owner'):
            return obj.owner == request.user
        
        return False


class CanManageBookings(permissions.BasePermission):
    """
    Permission for users who can manage bookings (admin, hotel owners)
    """
    def has_permission(self, request, view):
        return (
            request.user and
            request.user.is_authenticated and
            (request.user.is_admin_user() or request.user.is_hotel_owner())
        )


class CanManageProducts(permissions.BasePermission):
    """
    Permission for users who can manage products (admin, sellers)
    """
    def has_permission(self, request, view):
        return (
            request.user and
            request.user.is_authenticated and
            (request.user.is_admin_user() or request.user.is_seller())
        )


class IsActiveUser(permissions.BasePermission):
    """
    Permission to only allow active users to access the view
    """
    def has_permission(self, request, view):
        return (
            request.user and
            request.user.is_authenticated and
            request.user.is_active
        )
