"""
Notifications Admin - Django admin interface for notification models
"""
from django.contrib import admin
from django.utils.html import format_html
from django.urls import reverse
from django.utils.safestring import mark_safe
from .models import Notification, EmailTemplate, PushNotification, NotificationPreference


@admin.register(Notification)
class NotificationAdmin(admin.ModelAdmin):
    """
    Admin interface for Notification model
    """
    list_display = [
        'title', 'user', 'notification_type', 'is_read', 
        'created_at', 'read_at'
    ]
    list_filter = [
        'notification_type', 'is_read', 'created_at'
    ]
    search_fields = ['title', 'message', 'user__username', 'user__email']
    readonly_fields = ['id', 'created_at', 'updated_at', 'read_at']
    ordering = ['-created_at']
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('id', 'user', 'title', 'message', 'notification_type')
        }),
        ('Status', {
            'fields': ('is_read', 'read_at', 'action_url')
        }),
        ('Metadata', {
            'fields': ('metadata',),
            'classes': ('collapse',)
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    def get_queryset(self, request):
        return super().get_queryset(request).select_related('user')
    
    actions = ['mark_as_read', 'mark_as_unread']
    
    def mark_as_read(self, request, queryset):
        """Mark selected notifications as read"""
        count = 0
        for notification in queryset:
            if not notification.is_read:
                notification.mark_as_read()
                count += 1
        
        self.message_user(request, f'{count} notifications marked as read.')
    mark_as_read.short_description = "Mark selected notifications as read"
    
    def mark_as_unread(self, request, queryset):
        """Mark selected notifications as unread"""
        count = queryset.filter(is_read=True).update(is_read=False, read_at=None)
        self.message_user(request, f'{count} notifications marked as unread.')
    mark_as_unread.short_description = "Mark selected notifications as unread"


@admin.register(EmailTemplate)
class EmailTemplateAdmin(admin.ModelAdmin):
    """
    Admin interface for EmailTemplate model
    """
    list_display = ['name', 'subject', 'is_active', 'created_at', 'updated_at']
    list_filter = ['is_active', 'created_at']
    search_fields = ['name', 'subject']
    readonly_fields = ['id', 'created_at', 'updated_at']
    ordering = ['name']
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('id', 'name', 'subject', 'is_active')
        }),
        ('Content', {
            'fields': ('html_content', 'text_content')
        }),
        ('Variables', {
            'fields': ('variables',),
            'description': 'Available template variables (JSON format)'
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    actions = ['activate_templates', 'deactivate_templates']
    
    def activate_templates(self, request, queryset):
        """Activate selected templates"""
        count = queryset.update(is_active=True)
        self.message_user(request, f'{count} templates activated.')
    activate_templates.short_description = "Activate selected templates"
    
    def deactivate_templates(self, request, queryset):
        """Deactivate selected templates"""
        count = queryset.update(is_active=False)
        self.message_user(request, f'{count} templates deactivated.')
    deactivate_templates.short_description = "Deactivate selected templates"


@admin.register(PushNotification)
class PushNotificationAdmin(admin.ModelAdmin):
    """
    Admin interface for PushNotification model
    """
    list_display = [
        'title', 'user', 'status', 'sent_at', 'delivered_at', 'created_at'
    ]
    list_filter = ['status', 'created_at', 'sent_at']
    search_fields = ['title', 'body', 'user__username', 'user__email']
    readonly_fields = [
        'id', 'created_at', 'updated_at', 'sent_at', 
        'delivered_at', 'error_message'
    ]
    ordering = ['-created_at']
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('id', 'user', 'title', 'body')
        }),
        ('Status & Delivery', {
            'fields': ('status', 'device_token', 'sent_at', 'delivered_at', 'error_message')
        }),
        ('Data', {
            'fields': ('data',),
            'classes': ('collapse',)
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    def get_queryset(self, request):
        return super().get_queryset(request).select_related('user')
    
    def has_add_permission(self, request):
        """Disable adding push notifications through admin"""
        return False


@admin.register(NotificationPreference)
class NotificationPreferenceAdmin(admin.ModelAdmin):
    """
    Admin interface for NotificationPreference model
    """
    list_display = [
        'user', 'email_notifications', 'push_notifications', 
        'sms_notifications', 'updated_at'
    ]
    list_filter = [
        'email_notifications', 'push_notifications', 'sms_notifications',
        'booking_notifications', 'payment_notifications', 'promotion_notifications'
    ]
    search_fields = ['user__username', 'user__email']
    readonly_fields = ['id', 'created_at', 'updated_at']
    ordering = ['user__username']
    
    fieldsets = (
        ('User', {
            'fields': ('id', 'user')
        }),
        ('General Preferences', {
            'fields': (
                'email_notifications', 'push_notifications', 'sms_notifications'
            )
        }),
        ('Specific Preferences', {
            'fields': (
                'booking_notifications', 'payment_notifications',
                'promotion_notifications', 'system_notifications'
            )
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    def get_queryset(self, request):
        return super().get_queryset(request).select_related('user')


# Custom admin actions for bulk operations
def send_test_notification(modeladmin, request, queryset):
    """Send test notification to selected users"""
    from .services import NotificationService
    
    count = 0
    for user in queryset:
        NotificationService.create_notification(
            user=user,
            title="Test Notification",
            message="This is a test notification from the admin panel.",
            notification_type="INFO"
        )
        count += 1
    
    modeladmin.message_user(request, f'Test notification sent to {count} users.')

send_test_notification.short_description = "Send test notification to selected users"


# Register the action with User admin if it exists
try:
    from django.contrib.auth import get_user_model
    from django.contrib.auth.admin import UserAdmin
    
    User = get_user_model()
    
    # Get the existing UserAdmin
    existing_admin = admin.site._registry.get(User)
    if existing_admin:
        # Add our custom action to existing actions
        if hasattr(existing_admin, 'actions'):
            existing_admin.actions = list(existing_admin.actions or []) + [send_test_notification]
        else:
            existing_admin.actions = [send_test_notification]

except Exception:
    # If User admin doesn't exist or there's an error, skip
    pass