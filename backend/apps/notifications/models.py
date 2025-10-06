"""
Notifications Models - User notifications and messaging system
"""
import uuid
from django.db import models
from django.utils import timezone
from django.utils.translation import gettext_lazy as _


class BaseModel(models.Model):
    """
    Abstract base model with UUID primary key and timestamps
    """
    id = models.UUIDField(
        primary_key=True,
        default=uuid.uuid4,
        editable=False,
        help_text=_("Unique identifier")
    )
    
    created_at = models.DateTimeField(
        auto_now_add=True,
        help_text=_("Date and time when the record was created")
    )
    
    updated_at = models.DateTimeField(
        auto_now=True,
        help_text=_("Date and time when the record was last updated")
    )
    
    class Meta:
        abstract = True
        ordering = ['-created_at']


class Notification(BaseModel):
    """
    User notifications model
    """
    class NotificationType(models.TextChoices):
        INFO = 'INFO', _('Information')
        SUCCESS = 'SUCCESS', _('Success')
        WARNING = 'WARNING', _('Warning')
        ERROR = 'ERROR', _('Error')
        BOOKING = 'BOOKING', _('Booking')
        PAYMENT = 'PAYMENT', _('Payment')
        PROMOTION = 'PROMOTION', _('Promotion')
        SYSTEM = 'SYSTEM', _('System')
    
    user = models.ForeignKey(
        'accounts.User',
        on_delete=models.CASCADE,
        related_name='notifications',
        help_text=_("User who will receive the notification")
    )
    
    title = models.CharField(
        max_length=200,
        help_text=_("Notification title")
    )
    
    message = models.TextField(
        help_text=_("Notification message content")
    )
    
    notification_type = models.CharField(
        max_length=20,
        choices=NotificationType.choices,
        default=NotificationType.INFO,
        help_text=_("Type of notification")
    )
    
    is_read = models.BooleanField(
        default=False,
        help_text=_("Whether the notification has been read")
    )
    
    read_at = models.DateTimeField(
        null=True,
        blank=True,
        help_text=_("When the notification was read")
    )
    
    action_url = models.URLField(
        blank=True,
        help_text=_("URL to navigate when notification is clicked")
    )
    
    metadata = models.JSONField(
        default=dict,
        blank=True,
        help_text=_("Additional notification data")
    )
    
    class Meta:
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['user', '-created_at']),
            models.Index(fields=['user', 'is_read']),
            models.Index(fields=['notification_type']),
        ]
    
    def __str__(self):
        return f"{self.title} - {self.user.username}"
    
    def mark_as_read(self):
        """Mark notification as read"""
        if not self.is_read:
            self.is_read = True
            self.read_at = models.timezone.now()
            self.save(update_fields=['is_read', 'read_at'])


class EmailTemplate(BaseModel):
    """
    Email templates for automated emails
    """
    name = models.CharField(
        max_length=100,
        unique=True,
        help_text=_("Template name/identifier")
    )
    
    subject = models.CharField(
        max_length=200,
        help_text=_("Email subject template")
    )
    
    html_content = models.TextField(
        help_text=_("HTML email content template")
    )
    
    text_content = models.TextField(
        blank=True,
        help_text=_("Plain text email content template")
    )
    
    variables = models.JSONField(
        default=list,
        help_text=_("Available template variables")
    )
    
    is_active = models.BooleanField(
        default=True,
        help_text=_("Whether the template is active")
    )
    
    class Meta:
        ordering = ['name']
    
    def __str__(self):
        return self.name


class PushNotification(BaseModel):
    """
    Push notifications for mobile devices
    """
    class Status(models.TextChoices):
        PENDING = 'PENDING', _('Pending')
        SENT = 'SENT', _('Sent')
        FAILED = 'FAILED', _('Failed')
        DELIVERED = 'DELIVERED', _('Delivered')
    
    user = models.ForeignKey(
        'accounts.User',
        on_delete=models.CASCADE,
        related_name='push_notifications',
        help_text=_("Target user")
    )
    
    title = models.CharField(
        max_length=200,
        help_text=_("Push notification title")
    )
    
    body = models.TextField(
        help_text=_("Push notification body")
    )
    
    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.PENDING,
        help_text=_("Notification status")
    )
    
    device_token = models.CharField(
        max_length=255,
        blank=True,
        help_text=_("Device FCM token")
    )
    
    sent_at = models.DateTimeField(
        null=True,
        blank=True,
        help_text=_("When the notification was sent")
    )
    
    delivered_at = models.DateTimeField(
        null=True,
        blank=True,
        help_text=_("When the notification was delivered")
    )
    
    error_message = models.TextField(
        blank=True,
        help_text=_("Error message if sending failed")
    )
    
    data = models.JSONField(
        default=dict,
        blank=True,
        help_text=_("Additional push notification data")
    )
    
    class Meta:
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['user', '-created_at']),
            models.Index(fields=['status']),
            models.Index(fields=['sent_at']),
        ]
    
    def __str__(self):
        return f"{self.title} - {self.user.username}"


class NotificationPreference(BaseModel):
    """
    User notification preferences
    """
    user = models.OneToOneField(
        'accounts.User',
        on_delete=models.CASCADE,
        related_name='notification_preferences',
        help_text=_("User")
    )
    
    email_notifications = models.BooleanField(
        default=True,
        help_text=_("Enable email notifications")
    )
    
    push_notifications = models.BooleanField(
        default=True,
        help_text=_("Enable push notifications")
    )
    
    sms_notifications = models.BooleanField(
        default=False,
        help_text=_("Enable SMS notifications")
    )
    
    booking_notifications = models.BooleanField(
        default=True,
        help_text=_("Enable booking-related notifications")
    )
    
    payment_notifications = models.BooleanField(
        default=True,
        help_text=_("Enable payment-related notifications")
    )
    
    promotion_notifications = models.BooleanField(
        default=True,
        help_text=_("Enable promotional notifications")
    )
    
    system_notifications = models.BooleanField(
        default=True,
        help_text=_("Enable system notifications")
    )
    
    class Meta:
        verbose_name = _("Notification Preference")
        verbose_name_plural = _("Notification Preferences")
    
    def __str__(self):
        return f"Preferences for {self.user.username}"
