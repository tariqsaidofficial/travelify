"""
Manager setup for the accounts app.
This module is imported in the ready() method of AccountsConfig.
"""

def setup_managers():
    """
    Set up custom managers for the User model.
    This function is called from the ready() method of AccountsConfig.
    """
    from django.apps import apps
    
    # Get the User model using apps.get_model to avoid direct import
    User = apps.get_model('accounts', 'User')
    
    # Import managers here to avoid circular imports
    from .managers import (
        CustomUserManager, ActiveUserManager, VerifiedUserManager,
        HotelOwnerManager, SellerManager
    )
    
    # Set up the managers
    User.objects = CustomUserManager()
    User.active_users = ActiveUserManager()
    User.verified_users = VerifiedUserManager()
    User.hotel_owners = HotelOwnerManager()
    User.sellers = SellerManager()
    
    return User
