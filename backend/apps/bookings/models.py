"""
Bookings Models - Hotel booking management system
"""
import uuid
import random
import string
from datetime import datetime, timedelta
from django.db import models
from django.core.validators import MinValueValidator
from django.utils.translation import gettext_lazy as _
from django.contrib.auth import get_user_model

User = get_user_model()


class Booking(models.Model):
    """
    Hotel booking information and management
    """
    class Status(models.TextChoices):
        PENDING = 'PENDING', _('Pending')
        CONFIRMED = 'CONFIRMED', _('Confirmed')
        CANCELLED = 'CANCELLED', _('Cancelled')
        COMPLETED = 'COMPLETED', _('Completed')
        NO_SHOW = 'NO_SHOW', _('No Show')
    
    class PaymentStatus(models.TextChoices):
        PENDING = 'PENDING', _('Pending')
        PAID = 'PAID', _('Paid')
        PARTIALLY_PAID = 'PARTIALLY_PAID', _('Partially Paid')
        REFUNDED = 'REFUNDED', _('Refunded')
        FAILED = 'FAILED', _('Failed')
    
    # Primary key
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    
    # Relationships
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='bookings',
        help_text=_("User who made the booking")
    )
    
    hotel = models.ForeignKey(
        'hotels.Hotel',
        on_delete=models.CASCADE,
        related_name='bookings',
        help_text=_("Hotel being booked")
    )
    
    room_type = models.ForeignKey(
        'hotels.RoomType',
        on_delete=models.CASCADE,
        related_name='bookings',
        help_text=_("Room type being booked")
    )
    
    # Booking identification
    booking_number = models.CharField(
        max_length=20,
        unique=True,
        help_text=_("Unique booking reference number")
    )
    
    # Booking dates
    check_in_date = models.DateField(help_text=_("Check-in date"))
    check_out_date = models.DateField(help_text=_("Check-out date"))
    
    # Booking details
    num_guests = models.PositiveIntegerField(
        validators=[MinValueValidator(1)],
        help_text=_("Number of guests")
    )
    
    num_rooms = models.PositiveIntegerField(
        default=1,
        validators=[MinValueValidator(1)],
        help_text=_("Number of rooms")
    )
    
    # Pricing
    room_rate = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        help_text=_("Room rate per night")
    )
    
    total_amount = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        help_text=_("Total booking amount")
    )
    
    commission_amount = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0.00,
        help_text=_("Commission amount for platform")
    )
    
    taxes_amount = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0.00,
        help_text=_("Total taxes amount")
    )
    
    discount_amount = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0.00,
        help_text=_("Discount amount applied")
    )
    
    # Status tracking
    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.PENDING,
        help_text=_("Booking status")
    )
    
    payment_status = models.CharField(
        max_length=20,
        choices=PaymentStatus.choices,
        default=PaymentStatus.PENDING,
        help_text=_("Payment status")
    )
    
    # Additional information
    special_requests = models.TextField(
        blank=True,
        help_text=_("Special requests from guest")
    )
    
    # Contact information
    guest_name = models.CharField(
        max_length=200,
        help_text=_("Primary guest name")
    )
    
    guest_email = models.EmailField(
        help_text=_("Primary guest email")
    )
    
    guest_phone = models.CharField(
        max_length=20,
        help_text=_("Primary guest phone")
    )
    
    # Cancellation information
    cancelled_at = models.DateTimeField(
        null=True,
        blank=True,
        help_text=_("Cancellation date and time")
    )
    
    cancellation_reason = models.TextField(
        blank=True,
        help_text=_("Reason for cancellation")
    )
    
    # Loyalty points
    loyalty_points_earned = models.PositiveIntegerField(
        default=0,
        help_text=_("Loyalty points earned from this booking")
    )
    
    loyalty_points_used = models.PositiveIntegerField(
        default=0,
        help_text=_("Loyalty points used for this booking")
    )
    
    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'bookings'
        verbose_name = _('Booking')
        verbose_name_plural = _('Bookings')
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['user']),
            models.Index(fields=['hotel']),
            models.Index(fields=['booking_number']),
            models.Index(fields=['status']),
            models.Index(fields=['payment_status']),
            models.Index(fields=['check_in_date']),
            models.Index(fields=['created_at']),
        ]
    
    def __str__(self):
        return f"Booking {self.booking_number} - {self.hotel.name}"
    
    def save(self, *args, **kwargs):
        """Generate booking number if not provided"""
        if not self.booking_number:
            self.booking_number = self.generate_booking_number()
        super().save(*args, **kwargs)
    
    @staticmethod
    def generate_booking_number():
        """Generate unique booking number"""
        prefix = "TRV"
        timestamp = datetime.now().strftime("%Y%m%d")
        random_suffix = ''.join(random.choices(string.digits, k=4))
        return f"{prefix}{timestamp}{random_suffix}"
    
    def calculate_nights(self):
        """Calculate number of nights"""
        return (self.check_out_date - self.check_in_date).days
    
    def calculate_total_amount(self):
        """Calculate total booking amount"""
        nights = self.calculate_nights()
        subtotal = self.room_rate * nights * self.num_rooms
        total = subtotal + self.taxes_amount - self.discount_amount
        return max(total, 0)  # Ensure non-negative total
    
    def can_cancel(self):
        """Check if booking can be cancelled"""
        if self.status in [self.Status.CANCELLED, self.Status.COMPLETED]:
            return False
        
        # Check if it's within cancellation policy (e.g., 24 hours before check-in)
        cancellation_deadline = self.check_in_date - timedelta(days=1)
        return datetime.now().date() <= cancellation_deadline
    
    def cancel_booking(self, reason=""):
        """Cancel the booking"""
        if self.can_cancel():
            self.status = self.Status.CANCELLED
            self.cancelled_at = datetime.now()
            self.cancellation_reason = reason
            self.save(update_fields=['status', 'cancelled_at', 'cancellation_reason'])
            return True
        return False
    
    def confirm_booking(self):
        """Confirm the booking"""
        if self.status == self.Status.PENDING:
            self.status = self.Status.CONFIRMED
            self.save(update_fields=['status'])
            
            # Award loyalty points
            points = int(self.total_amount / 10)  # 1 point per 10 currency units
            self.loyalty_points_earned = points
            self.user.add_loyalty_points(points)
            self.save(update_fields=['loyalty_points_earned'])
    
    def is_active(self):
        """Check if booking is active"""
        return self.status in [self.Status.PENDING, self.Status.CONFIRMED]
    
    def is_past_checkout(self):
        """Check if booking is past checkout date"""
        return datetime.now().date() > self.check_out_date


class BookingGuest(models.Model):
    """
    Additional guests information for booking
    """
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    
    booking = models.ForeignKey(
        Booking,
        on_delete=models.CASCADE,
        related_name='guests',
        help_text=_("Booking this guest belongs to")
    )
    
    # Guest information
    first_name = models.CharField(
        max_length=100,
        help_text=_("Guest first name")
    )
    
    last_name = models.CharField(
        max_length=100,
        help_text=_("Guest last name")
    )
    
    email = models.EmailField(
        blank=True,
        help_text=_("Guest email address")
    )
    
    phone = models.CharField(
        max_length=20,
        blank=True,
        help_text=_("Guest phone number")
    )
    
    # Additional details
    age_group = models.CharField(
        max_length=20,
        choices=[
            ('ADULT', _('Adult')),
            ('CHILD', _('Child')),
            ('INFANT', _('Infant')),
        ],
        default='ADULT',
        help_text=_("Guest age group")
    )
    
    special_needs = models.TextField(
        blank=True,
        help_text=_("Special needs or requirements")
    )
    
    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'booking_guests'
        verbose_name = _('Booking Guest')
        verbose_name_plural = _('Booking Guests')
        ordering = ['last_name', 'first_name']
    
    def __str__(self):
        return f"{self.first_name} {self.last_name} - {self.booking.booking_number}"
    
    def get_full_name(self):
        """Get guest full name"""
        return f"{self.first_name} {self.last_name}".strip()


class BookingHistory(models.Model):
    """
    Track booking status changes and history
    """
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    
    booking = models.ForeignKey(
        Booking,
        on_delete=models.CASCADE,
        related_name='history',
        help_text=_("Booking this history entry belongs to")
    )
    
    # Status change information
    previous_status = models.CharField(
        max_length=20,
        choices=Booking.Status.choices,
        help_text=_("Previous booking status")
    )
    
    new_status = models.CharField(
        max_length=20,
        choices=Booking.Status.choices,
        help_text=_("New booking status")
    )
    
    # Change details
    changed_by = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='booking_changes',
        help_text=_("User who made the change")
    )
    
    reason = models.TextField(
        blank=True,
        help_text=_("Reason for status change")
    )
    
    notes = models.TextField(
        blank=True,
        help_text=_("Additional notes")
    )
    
    # Timestamp
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        db_table = 'booking_history'
        verbose_name = _('Booking History')
        verbose_name_plural = _('Booking History')
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.booking.booking_number}: {self.previous_status} → {self.new_status}"
