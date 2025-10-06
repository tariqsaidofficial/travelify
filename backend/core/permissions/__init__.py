"""
Core Permissions Package - Custom permission classes
"""
from .custom import (
    IsAdminUser,
    IsHotelOwner,
    IsSeller,
    IsVerifiedUser,
    IsOwnerOrReadOnly,
    IsBookingOwner,
    IsHotelOwnerOrReadOnly,
    IsProductOwnerOrReadOnly,
    IsAdminOrOwner,
    CanManageBookings,
    CanManageProducts,
    IsActiveUser,
)

__all__ = [
    'IsAdminUser',
    'IsHotelOwner',
    'IsSeller',
    'IsVerifiedUser',
    'IsOwnerOrReadOnly',
    'IsBookingOwner',
    'IsHotelOwnerOrReadOnly',
    'IsProductOwnerOrReadOnly',
    'IsAdminOrOwner',
    'CanManageBookings',
    'CanManageProducts',
    'IsActiveUser',
]
