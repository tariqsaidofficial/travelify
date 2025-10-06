"""
Accounts Models - User management and authentication
"""
import uuid
from datetime import timedelta
from django.contrib.auth.models import AbstractUser
from django.db import models
from django.core.validators import RegexValidator
from django.utils.translation import gettext_lazy as _
from django.utils import timezone
from django.utils.crypto import get_random_string


class User(AbstractUser):
    """
    Custom User model extending Django's AbstractUser
    """
    
    class Role(models.TextChoices):
        GUEST = 'GUEST', _('Guest')
        USER = 'USER', _('User')
        ADMIN = 'ADMIN', _('Admin')
        HOTEL_OWNER = 'HOTEL_OWNER', _('Hotel Owner')
        SELLER = 'SELLER', _('Seller')
        SUPER_ADMIN = 'SUPER_ADMIN', _('Super Admin')
    
    class Currency(models.TextChoices):
        USD = 'USD', _('US Dollar')
        EUR = 'EUR', _('Euro')
        SAR = 'SAR', _('Saudi Riyal')
        AED = 'AED', _('UAE Dirham')
        EGP = 'EGP', _('Egyptian Pound')
    
    class Language(models.TextChoices):
        EN = 'en', _('English')
        AR = 'ar', _('Arabic')
    
    # Primary key
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    
    # Contact information
    phone_regex = RegexValidator(
        regex=r'^\+?1?\d{9,15}$',
        message=_("Phone number must be entered in the format: '+999999999'. Up to 15 digits allowed.")
    )
    phone_number = models.CharField(
        validators=[phone_regex], 
        max_length=17, 
        blank=True,
        help_text=_("Phone number with country code")
    )
    
    # User role and status
    role = models.CharField(
        max_length=20,
        choices=Role.choices,
        default=Role.USER,
        help_text=_("User role in the system")
    )
    
    is_verified = models.BooleanField(
        default=False,
        help_text=_("Designates whether this user has verified their email address.")
    )
    
    # Loyalty system
    loyalty_points = models.PositiveIntegerField(
        default=0,
        help_text=_("Total loyalty points earned by user")
    )
    
    # Profile information
    profile_picture = models.URLField(
        blank=True,
        null=True,
        help_text=_("URL to user's profile picture")
    )
    
    # Preferences
    preferred_language = models.CharField(
        max_length=5,
        choices=Language.choices,
        default=Language.EN,
        help_text=_("User's preferred language")
    )
    
    preferred_currency = models.CharField(
        max_length=3,
        choices=Currency.choices,
        default=Currency.USD,
        help_text=_("User's preferred currency")
    )
    
    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    # Custom managers
    objects = None  # Will be set from managers.py to avoid circular import
    active_users = None
    verified_users = None
    hotel_owners = None
    sellers = None
    
    class Meta:
        db_table = 'users'
        verbose_name = _('User')
        verbose_name_plural = _('Users')
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['email']),
            models.Index(fields=['role']),
            models.Index(fields=['is_verified']),
            models.Index(fields=['created_at']),
        ]
    
    def __str__(self):
        return f"{self.get_full_name()} ({self.email})"
    
    def get_full_name(self):
        """Return the first_name plus the last_name, with a space in between."""
        full_name = f"{self.first_name} {self.last_name}".strip()
        return full_name or self.username
    
    def add_loyalty_points(self, points):
        """Add loyalty points to user account"""
        self.loyalty_points += points
        self.save(update_fields=['loyalty_points'])
    
    def deduct_loyalty_points(self, points):
        """Deduct loyalty points from user account"""
        if self.loyalty_points >= points:
            self.loyalty_points -= points
            self.save(update_fields=['loyalty_points'])
            return True
        return False
    
    def is_hotel_owner(self):
        """Check if user is a hotel owner"""
        return self.role == self.Role.HOTEL_OWNER
    
    def is_seller(self):
        """Check if user is a seller"""
        return self.role == self.Role.SELLER
    
    def is_admin_user(self):
        """Check if user has admin privileges"""
        return self.role in [self.Role.ADMIN, self.Role.SUPER_ADMIN]


class UserProfile(models.Model):
    """
    Extended user profile information
    """
    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name='profile'
    )
    
    # Additional profile fields
    bio = models.TextField(
        blank=True,
        max_length=500,
        help_text=_("Short bio about the user")
    )
    
    birth_date = models.DateField(
        blank=True,
        null=True,
        help_text=_("User's birth date")
    )
    
    # Address information
    address = models.TextField(blank=True)
    city = models.CharField(max_length=100, blank=True)
    country = models.CharField(max_length=100, blank=True)
    postal_code = models.CharField(max_length=20, blank=True)
    
    # Notification preferences
    email_notifications = models.BooleanField(
        default=True,
        help_text=_("Receive email notifications")
    )
    
    sms_notifications = models.BooleanField(
        default=False,
        help_text=_("Receive SMS notifications")
    )
    
    push_notifications = models.BooleanField(
        default=True,
        help_text=_("Receive push notifications")
    )
    
    # Marketing preferences
    marketing_emails = models.BooleanField(
        default=False,
        help_text=_("Receive marketing emails")
    )
    
    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'user_profiles'
        verbose_name = _('User Profile')
        verbose_name_plural = _('User Profiles')
    
    def __str__(self):
        return f"{self.user.get_full_name()}'s Profile"


class PasswordResetToken(models.Model):
    """
    Model for password reset tokens
    """
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='password_reset_tokens'
    )
    token = models.CharField(max_length=100, unique=True)
    created_at = models.DateTimeField(auto_now_add=True)
    expires_at = models.DateTimeField()
    is_used = models.BooleanField(default=False)
    
    class Meta:
        db_table = 'password_reset_tokens'
        verbose_name = _('Password Reset Token')
        verbose_name_plural = _('Password Reset Tokens')
        ordering = ['-created_at']
    
    def save(self, *args, **kwargs):
        if not self.token:
            self.token = get_random_string(64)
        if not self.expires_at:
            self.expires_at = timezone.now() + timedelta(hours=24)
        super().save(*args, **kwargs)
    
    def is_valid(self):
        """Check if token is still valid"""
        return not self.is_used and timezone.now() < self.expires_at
    
    def use_token(self):
        """Mark token as used"""
        self.is_used = True
        self.save(update_fields=['is_used'])
    
    @classmethod
    def create_for_user(cls, user):
        """Create a new password reset token for user"""
        # Invalidate existing tokens
        cls.objects.filter(user=user, is_used=False).update(is_used=True)
        
        # Create new token
        return cls.objects.create(user=user)
    
    def __str__(self):
        return f"Password reset token for {self.user.email}"


class EmailVerificationToken(models.Model):
    """
    Model for email verification tokens
    """
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='email_verification_tokens'
    )
    token = models.CharField(max_length=100, unique=True)
    created_at = models.DateTimeField(auto_now_add=True)
    expires_at = models.DateTimeField()
    is_used = models.BooleanField(default=False)
    
    class Meta:
        db_table = 'email_verification_tokens'
        verbose_name = _('Email Verification Token')
        verbose_name_plural = _('Email Verification Tokens')
        ordering = ['-created_at']
    
    def save(self, *args, **kwargs):
        if not self.token:
            self.token = get_random_string(64)
        if not self.expires_at:
            self.expires_at = timezone.now() + timedelta(hours=48)
        super().save(*args, **kwargs)
    
    def is_valid(self):
        """Check if token is still valid"""
        return not self.is_used and timezone.now() < self.expires_at
    
    def use_token(self):
        """Mark token as used and verify user"""
        self.is_used = True
        self.user.is_verified = True
        self.save(update_fields=['is_used'])
        self.user.save(update_fields=['is_verified'])
    
    @classmethod
    def create_for_user(cls, user):
        """Create a new email verification token for user"""
        # Invalidate existing tokens
        cls.objects.filter(user=user, is_used=False).update(is_used=True)
        
        # Create new token
        return cls.objects.create(user=user)
    
    def __str__(self):
        return f"Email verification token for {self.user.email}"
