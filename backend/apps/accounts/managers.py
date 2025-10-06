"""
Accounts Managers - Custom user managers for the User model
"""
from django.contrib.auth.models import BaseUserManager
from django.core.exceptions import ValidationError
from django.core.validators import validate_email
from django.utils.translation import gettext_lazy as _


class CustomUserManager(BaseUserManager):
    """
    Custom user manager for the User model
    """
    
    def _create_user(self, email, password, **extra_fields):
        """
        Create and save a user with the given email and password
        """
        if not email:
            raise ValueError(_('The Email field must be set'))
        
        # Validate email format
        try:
            validate_email(email)
        except ValidationError:
            raise ValueError(_('Invalid email format'))
        
        email = self.normalize_email(email)
        user = self.model(email=email, **extra_fields)
        
        if password:
            user.set_password(password)
        else:
            user.set_unusable_password()
        
        user.save(using=self._db)
        return user
    
    def create_user(self, email, password=None, **extra_fields):
        """
        Create and save a regular user with the given email and password
        """
        extra_fields.setdefault('is_staff', False)
        extra_fields.setdefault('is_superuser', False)
        extra_fields.setdefault('role', 'USER')
        
        # Set username to email if not provided
        if 'username' not in extra_fields:
            extra_fields['username'] = email
        
        return self._create_user(email, password, **extra_fields)
    
    def create_superuser(self, email, password=None, **extra_fields):
        """
        Create and save a superuser with the given email and password
        """
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)
        extra_fields.setdefault('is_active', True)
        extra_fields.setdefault('is_verified', True)
        extra_fields.setdefault('role', 'SUPER_ADMIN')
        
        if extra_fields.get('is_staff') is not True:
            raise ValueError(_('Superuser must have is_staff=True.'))
        if extra_fields.get('is_superuser') is not True:
            raise ValueError(_('Superuser must have is_superuser=True.'))
        
        # Set username to email if not provided
        if 'username' not in extra_fields:
            extra_fields['username'] = email
        
        return self._create_user(email, password, **extra_fields)
    
    def create_hotel_owner(self, email, password=None, **extra_fields):
        """
        Create and save a hotel owner with the given email and password
        """
        extra_fields.setdefault('role', 'HOTEL_OWNER')
        extra_fields.setdefault('is_staff', False)
        extra_fields.setdefault('is_superuser', False)
        
        return self.create_user(email, password, **extra_fields)
    
    def create_seller(self, email, password=None, **extra_fields):
        """
        Create and save a seller with the given email and password
        """
        extra_fields.setdefault('role', 'SELLER')
        extra_fields.setdefault('is_staff', False)
        extra_fields.setdefault('is_superuser', False)
        
        return self.create_user(email, password, **extra_fields)


class ActiveUserManager(BaseUserManager):
    """
    Manager that returns only active users
    """
    
    def get_queryset(self):
        """
        Return queryset filtered to active users only
        """
        return super().get_queryset().filter(is_active=True)


class VerifiedUserManager(BaseUserManager):
    """
    Manager that returns only verified users
    """
    
    def get_queryset(self):
        """
        Return queryset filtered to verified users only
        """
        return super().get_queryset().filter(is_verified=True, is_active=True)


class HotelOwnerManager(BaseUserManager):
    """
    Manager that returns only hotel owners
    """
    
    def get_queryset(self):
        """
        Return queryset filtered to hotel owners only
        """
        return super().get_queryset().filter(role='HOTEL_OWNER', is_active=True)


class SellerManager(BaseUserManager):
    """
    Manager that returns only sellers
    """
    
    def get_queryset(self):
        """
        Return queryset filtered to sellers only
        """
        return super().get_queryset().filter(role='SELLER', is_active=True)
