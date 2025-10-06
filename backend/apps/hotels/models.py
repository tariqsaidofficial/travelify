"""
Hotels Models - Hotel management and booking system
"""
import uuid
from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator
from django.utils.translation import gettext_lazy as _
from django.contrib.auth import get_user_model

User = get_user_model()


class HotelAmenity(models.Model):
    """
    Hotel amenities catalog
    """
    class Category(models.TextChoices):
        GENERAL = 'GENERAL', _('General')
        ROOM = 'ROOM', _('Room')
        BATHROOM = 'BATHROOM', _('Bathroom')
        ENTERTAINMENT = 'ENTERTAINMENT', _('Entertainment')
        BUSINESS = 'BUSINESS', _('Business')
        WELLNESS = 'WELLNESS', _('Wellness')
        FOOD = 'FOOD', _('Food & Drink')
        TRANSPORT = 'TRANSPORT', _('Transport')
    
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    name = models.CharField(max_length=100, unique=True)
    icon = models.CharField(max_length=50, blank=True)
    category = models.CharField(
        max_length=20,
        choices=Category.choices,
        default=Category.GENERAL
    )
    description = models.TextField(blank=True)
    is_active = models.BooleanField(default=True)
    
    class Meta:
        db_table = 'hotel_amenities'
        verbose_name = _('Hotel Amenity')
        verbose_name_plural = _('Hotel Amenities')
        ordering = ['category', 'name']
    
    def __str__(self):
        return self.name


class Hotel(models.Model):
    """
    Hotel information and management
    """
    class Status(models.TextChoices):
        PENDING = 'PENDING', _('Pending Approval')
        ACTIVE = 'ACTIVE', _('Active')
        INACTIVE = 'INACTIVE', _('Inactive')
        SUSPENDED = 'SUSPENDED', _('Suspended')
    
    # Primary key
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    
    # Owner information
    owner = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='owned_hotels',
        help_text=_("Hotel owner")
    )
    
    # Basic information
    name = models.CharField(max_length=200, help_text=_("Hotel name"))
    description = models.TextField(help_text=_("Hotel description"))
    
    # Location information
    address = models.TextField(help_text=_("Hotel address"))
    city = models.CharField(max_length=100, help_text=_("City"))
    country = models.CharField(max_length=100, help_text=_("Country"))
    location_lat = models.DecimalField(
        max_digits=10, 
        decimal_places=8,
        null=True,
        blank=True,
        help_text=_("Latitude coordinate")
    )
    location_lng = models.DecimalField(
        max_digits=11, 
        decimal_places=8,
        null=True,
        blank=True,
        help_text=_("Longitude coordinate")
    )
    
    # Rating and reviews
    rating_avg = models.DecimalField(
        max_digits=3,
        decimal_places=2,
        default=0.00,
        validators=[MinValueValidator(0), MaxValueValidator(5)],
        help_text=_("Average rating")
    )
    total_reviews = models.PositiveIntegerField(
        default=0,
        help_text=_("Total number of reviews")
    )
    
    # Status and availability
    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.PENDING,
        help_text=_("Hotel status")
    )
    
    # Check-in/out times
    check_in_time = models.TimeField(
        default='14:00',
        help_text=_("Default check-in time")
    )
    check_out_time = models.TimeField(
        default='12:00',
        help_text=_("Default check-out time")
    )
    
    # Additional information (JSON fields)
    amenities = models.ManyToManyField(
        HotelAmenity,
        blank=True,
        related_name='hotels',
        help_text=_("Hotel amenities")
    )
    
    images = models.JSONField(
        default=list,
        blank=True,
        help_text=_("Hotel images URLs")
    )
    
    policies = models.JSONField(
        default=dict,
        blank=True,
        help_text=_("Hotel policies")
    )
    
    # Contact information
    phone = models.CharField(max_length=20, blank=True)
    email = models.EmailField(blank=True)
    website = models.URLField(blank=True)
    
    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'hotels'
        verbose_name = _('Hotel')
        verbose_name_plural = _('Hotels')
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['owner']),
            models.Index(fields=['city', 'country']),
            models.Index(fields=['status']),
            models.Index(fields=['rating_avg']),
            models.Index(fields=['created_at']),
        ]
    
    def __str__(self):
        return f"{self.name} - {self.city}, {self.country}"
    
    def is_active(self):
        """Check if hotel is active"""
        return self.status == self.Status.ACTIVE
    
    def calculate_rating(self):
        """Recalculate average rating from reviews"""
        reviews = self.reviews.filter(is_verified=True)
        if reviews.exists():
            avg_rating = reviews.aggregate(
                avg=models.Avg('rating')
            )['avg']
            self.rating_avg = round(avg_rating, 2)
            self.total_reviews = reviews.count()
            self.save(update_fields=['rating_avg', 'total_reviews'])
    
    def get_available_rooms(self, check_in, check_out):
        """Get available room types for given dates"""
        return self.room_types.filter(
            is_available=True,
            availabilities__date__range=[check_in, check_out],
            availabilities__available_rooms__gt=0
        ).distinct()


class RoomType(models.Model):
    """
    Hotel room types and configurations
    """
    # Primary key
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    
    # Hotel relationship
    hotel = models.ForeignKey(
        Hotel,
        on_delete=models.CASCADE,
        related_name='room_types',
        help_text=_("Hotel this room type belongs to")
    )
    
    # Room information
    name = models.CharField(max_length=100, help_text=_("Room type name"))
    description = models.TextField(help_text=_("Room type description"))
    capacity = models.PositiveIntegerField(
        help_text=_("Maximum number of guests")
    )
    
    # Pricing
    base_price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        help_text=_("Base price per night")
    )
    
    # Room details
    size_sqm = models.PositiveIntegerField(
        null=True,
        blank=True,
        help_text=_("Room size in square meters")
    )
    
    bed_type = models.CharField(
        max_length=50,
        blank=True,
        help_text=_("Type of bed (e.g., King, Queen, Twin)")
    )
    
    # Availability
    is_available = models.BooleanField(
        default=True,
        help_text=_("Room type is available for booking")
    )
    
    quantity = models.PositiveIntegerField(
        default=1,
        help_text=_("Number of rooms of this type")
    )
    
    # Media and amenities
    images = models.JSONField(
        default=list,
        blank=True,
        help_text=_("Room images URLs")
    )
    
    amenities = models.JSONField(
        default=list,
        blank=True,
        help_text=_("Room-specific amenities")
    )
    
    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'room_types'
        verbose_name = _('Room Type')
        verbose_name_plural = _('Room Types')
        ordering = ['hotel', 'base_price']
        unique_together = ['hotel', 'name']
    
    def __str__(self):
        return f"{self.hotel.name} - {self.name}"


class Availability(models.Model):
    """
    Room availability and dynamic pricing
    """
    # Primary key
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    
    # Room type relationship
    room_type = models.ForeignKey(
        RoomType,
        on_delete=models.CASCADE,
        related_name='availabilities',
        help_text=_("Room type")
    )
    
    # Date and availability
    date = models.DateField(help_text=_("Date"))
    available_rooms = models.PositiveIntegerField(
        help_text=_("Number of available rooms for this date")
    )
    
    # Dynamic pricing
    price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        help_text=_("Price for this specific date")
    )
    
    # Special conditions
    min_stay = models.PositiveIntegerField(
        default=1,
        help_text=_("Minimum nights required")
    )
    
    is_blocked = models.BooleanField(
        default=False,
        help_text=_("Date is blocked for booking")
    )
    
    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'room_availabilities'
        verbose_name = _('Room Availability')
        verbose_name_plural = _('Room Availabilities')
        unique_together = ['room_type', 'date']
        ordering = ['date']
        indexes = [
            models.Index(fields=['room_type', 'date']),
            models.Index(fields=['date']),
        ]
    
    def __str__(self):
        return f"{self.room_type} - {self.date}"


class Review(models.Model):
    """
    Hotel reviews and ratings
    """
    # Primary key
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    
    # Relationships
    hotel = models.ForeignKey(
        Hotel,
        on_delete=models.CASCADE,
        related_name='reviews',
        help_text=_("Hotel being reviewed")
    )
    
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='hotel_reviews',
        help_text=_("User who wrote the review")
    )
    
    # Review content
    rating = models.PositiveIntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(5)],
        help_text=_("Rating from 1 to 5 stars")
    )
    
    title = models.CharField(
        max_length=200,
        blank=True,
        help_text=_("Review title")
    )
    
    comment = models.TextField(
        help_text=_("Review comment")
    )
    
    # Review categories (optional detailed ratings)
    cleanliness_rating = models.PositiveIntegerField(
        null=True,
        blank=True,
        validators=[MinValueValidator(1), MaxValueValidator(5)]
    )
    
    service_rating = models.PositiveIntegerField(
        null=True,
        blank=True,
        validators=[MinValueValidator(1), MaxValueValidator(5)]
    )
    
    location_rating = models.PositiveIntegerField(
        null=True,
        blank=True,
        validators=[MinValueValidator(1), MaxValueValidator(5)]
    )
    
    value_rating = models.PositiveIntegerField(
        null=True,
        blank=True,
        validators=[MinValueValidator(1), MaxValueValidator(5)]
    )
    
    # Status and verification
    is_verified = models.BooleanField(
        default=False,
        help_text=_("Review has been verified")
    )
    
    is_featured = models.BooleanField(
        default=False,
        help_text=_("Featured review")
    )
    
    # Response from hotel
    hotel_response = models.TextField(
        blank=True,
        help_text=_("Hotel's response to the review")
    )
    
    hotel_response_date = models.DateTimeField(
        null=True,
        blank=True,
        help_text=_("Date of hotel response")
    )
    
    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'hotel_reviews'
        verbose_name = _('Hotel Review')
        verbose_name_plural = _('Hotel Reviews')
        ordering = ['-created_at']
        unique_together = ['hotel', 'user']  # One review per user per hotel
        indexes = [
            models.Index(fields=['hotel', 'is_verified']),
            models.Index(fields=['rating']),
            models.Index(fields=['created_at']),
        ]
    
    def __str__(self):
        return f"{self.user.get_full_name()} - {self.hotel.name} ({self.rating}★)"
    
    def save(self, *args, **kwargs):
        """Update hotel rating when review is saved"""
        super().save(*args, **kwargs)
        if self.is_verified:
            self.hotel.calculate_rating()


class Favorite(models.Model):
    """
    User's favorite hotels
    """
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='favorite_hotels'
    )
    
    hotel = models.ForeignKey(
        Hotel,
        on_delete=models.CASCADE,
        related_name='favorited_by'
    )
    
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        db_table = 'hotel_favorites'
        verbose_name = _('Favorite Hotel')
        verbose_name_plural = _('Favorite Hotels')
        unique_together = ['user', 'hotel']
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.user.get_full_name()} - {self.hotel.name}"
