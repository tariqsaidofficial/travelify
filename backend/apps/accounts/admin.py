"""
Accounts Admin - Django admin configuration for user management
"""
from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from django.utils.translation import gettext_lazy as _
from django.utils.html import format_html
from .models import User, UserProfile


class UserProfileInline(admin.StackedInline):
    """
    Inline admin for user profile
    """
    model = UserProfile
    can_delete = False
    verbose_name_plural = _('Profile Information')
    fields = [
        'bio', 'birth_date', 'address', 'city', 'country', 'postal_code',
        'email_notifications', 'sms_notifications', 'push_notifications',
        'marketing_emails'
    ]


@admin.register(User)
class UserAdmin(BaseUserAdmin):
    """
    Custom admin for User model
    """
    inlines = [UserProfileInline]
    
    # List display configuration
    list_display = [
        'username', 'email', 'get_full_name', 'role', 'is_verified',
        'loyalty_points', 'is_active', 'created_at'
    ]
    
    list_filter = [
        'role', 'is_verified', 'is_active', 'is_staff', 'is_superuser',
        'preferred_language', 'preferred_currency', 'created_at'
    ]
    
    search_fields = ['username', 'email', 'first_name', 'last_name', 'phone_number']
    
    ordering = ['-created_at']
    
    # Fieldsets for editing existing users
    fieldsets = (
        (None, {
            'fields': ('username', 'password')
        }),
        (_('Personal info'), {
            'fields': (
                'first_name', 'last_name', 'email', 'phone_number',
                'profile_picture'
            )
        }),
        (_('Role & Status'), {
            'fields': ('role', 'is_verified', 'loyalty_points')
        }),
        (_('Preferences'), {
            'fields': ('preferred_language', 'preferred_currency')
        }),
        (_('Permissions'), {
            'fields': ('is_active', 'is_staff', 'is_superuser', 'groups', 'user_permissions'),
            'classes': ['collapse']
        }),
        (_('Important dates'), {
            'fields': ('last_login', 'created_at', 'updated_at'),
            'classes': ['collapse']
        }),
    )
    
    # Fieldsets for adding new users
    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': (
                'username', 'email', 'first_name', 'last_name',
                'password1', 'password2', 'role'
            ),
        }),
    )
    
    readonly_fields = ['created_at', 'updated_at', 'last_login']
    
    # Custom methods for list display
    def get_full_name(self, obj):
        """Display full name"""
        return obj.get_full_name() or '-'
    get_full_name.short_description = _('Full Name')
    
    # Custom actions
    actions = ['activate_users', 'deactivate_users', 'verify_users', 'add_bonus_points']
    
    def activate_users(self, request, queryset):
        """Activate selected users"""
        updated = queryset.update(is_active=True)
        self.message_user(
            request,
            f'{updated} users were successfully activated.'
        )
    activate_users.short_description = _('Activate selected users')
    
    def deactivate_users(self, request, queryset):
        """Deactivate selected users"""
        updated = queryset.update(is_active=False)
        self.message_user(
            request,
            f'{updated} users were successfully deactivated.'
        )
    deactivate_users.short_description = _('Deactivate selected users')
    
    def verify_users(self, request, queryset):
        """Verify selected users"""
        updated = queryset.update(is_verified=True)
        self.message_user(
            request,
            f'{updated} users were successfully verified.'
        )
    verify_users.short_description = _('Verify selected users')
    
    def add_bonus_points(self, request, queryset):
        """Add bonus points to selected users"""
        bonus_points = 50  # Configurable bonus
        for user in queryset:
            user.add_loyalty_points(bonus_points)
            
            # Log the bonus
            from apps.loyalty.models import LoyaltyPointLog
            LoyaltyPointLog.objects.create(
                user=user,
                points=bonus_points,
                action_type=LoyaltyPointLog.ActionType.EARNED_BONUS,
                description=f"Admin bonus points added by {request.user.username}",
                balance_before=user.loyalty_points - bonus_points,
                balance_after=user.loyalty_points,
                created_by=request.user
            )
        
        self.message_user(
            request,
            f'{bonus_points} bonus points added to {queryset.count()} users.'
        )
    add_bonus_points.short_description = _('Add 50 bonus points to selected users')


@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    """
    Admin for UserProfile model
    """
    list_display = [
        'user', 'city', 'country', 'email_notifications',
        'sms_notifications', 'created_at'
    ]
    
    list_filter = [
        'email_notifications', 'sms_notifications', 'push_notifications',
        'marketing_emails', 'country', 'created_at'
    ]
    
    search_fields = ['user__username', 'user__email', 'city', 'country']
    
    fieldsets = (
        (_('User'), {
            'fields': ('user',)
        }),
        (_('Personal Information'), {
            'fields': ('bio', 'birth_date')
        }),
        (_('Address'), {
            'fields': ('address', 'city', 'country', 'postal_code')
        }),
        (_('Notification Preferences'), {
            'fields': (
                'email_notifications', 'sms_notifications',
                'push_notifications', 'marketing_emails'
            )
        }),
    )
    
    readonly_fields = ['created_at', 'updated_at']
