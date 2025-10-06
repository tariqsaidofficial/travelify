"""
Loyalty Admin Configuration
"""
from django.contrib import admin
from django.utils.html import format_html
from .models import LoyaltyTier, RewardCategory, Reward, LoyaltyPointLog, UserReward


@admin.register(LoyaltyTier)
class LoyaltyTierAdmin(admin.ModelAdmin):
    """Admin interface for Loyalty Tiers"""
    list_display = ('name', 'min_points', 'description', 'is_active', 'created_at')
    list_filter = ('is_active', 'created_at')
    search_fields = ('name', 'description')
    ordering = ('min_points',)
    
    fieldsets = (
        (None, {
            'fields': ('name', 'min_points', 'description', 'is_active')
        }),
        ('Metadata', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    readonly_fields = ('created_at', 'updated_at')


@admin.register(RewardCategory)
class RewardCategoryAdmin(admin.ModelAdmin):
    """Admin interface for Reward Categories"""
    list_display = ('name', 'description', 'is_active', 'created_at')
    list_filter = ('is_active', 'created_at')
    search_fields = ('name', 'description')
    ordering = ('name',)
    
    fieldsets = (
        (None, {
            'fields': ('name', 'description', 'is_active')
        }),
        ('Metadata', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    readonly_fields = ('created_at', 'updated_at')


@admin.register(Reward)
class RewardAdmin(admin.ModelAdmin):
    """Admin interface for Rewards"""
    list_display = ('name', 'category', 'points_required', 'type', 'status', 'created_at')
    list_filter = ('category', 'type', 'status', 'created_at')
    search_fields = ('name', 'description')
    ordering = ('points_required',)
    
    fieldsets = (
        (None, {
            'fields': ('name', 'description', 'category', 'type')
        }),
        ('Points & Value', {
            'fields': ('points_required', 'value', 'status')
        }),
        ('Availability', {
            'fields': ('valid_from', 'valid_until', 'max_redemptions_per_user'),
            'classes': ('collapse',)
        }),
        ('Metadata', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    readonly_fields = ('created_at', 'updated_at')
    
    def get_queryset(self, request):
        return super().get_queryset(request).select_related('category')


@admin.register(LoyaltyPointLog)
class LoyaltyPointLogAdmin(admin.ModelAdmin):
    """Admin interface for Loyalty Point Logs"""
    list_display = ('user', 'points', 'action_type', 'description', 'created_at')
    list_filter = ('action_type', 'created_at')
    search_fields = ('user__username', 'user__email', 'description')
    ordering = ('-created_at',)
    
    fieldsets = (
        (None, {
            'fields': ('user', 'points', 'action_type', 'description')
        }),
        ('References', {
            'fields': ('reference_id',),
            'classes': ('collapse',)
        }),
        ('Metadata', {
            'fields': ('created_at',),
            'classes': ('collapse',)
        }),
    )
    readonly_fields = ('created_at',)
    
    def get_queryset(self, request):
        return super().get_queryset(request).select_related('user')
    
    def colored_transaction_type(self, obj):
        """Display colored transaction type"""
        colors = {
            'earned': 'green',
            'redeemed': 'red',
            'expired': 'orange',
            'refunded': 'blue'
        }
        color = colors.get(obj.transaction_type, 'black')
        return format_html(
            '<span style="color: {};">{}</span>',
            color,
            obj.get_transaction_type_display()
        )
    colored_transaction_type.short_description = 'Transaction Type'


@admin.register(UserReward)
class UserRewardAdmin(admin.ModelAdmin):
    """Admin interface for User Rewards"""
    list_display = ('user', 'reward', 'status', 'created_at', 'updated_at')
    list_filter = ('status', 'created_at', 'updated_at')
    search_fields = ('user__username', 'user__email', 'reward__name')
    ordering = ('-created_at',)
    
    fieldsets = (
        (None, {
            'fields': ('user', 'reward', 'status')
        }),
        ('Metadata', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    readonly_fields = ('created_at', 'updated_at')
    
    def get_queryset(self, request):
        return super().get_queryset(request).select_related('user', 'reward')
    
    def colored_status(self, obj):
        """Display colored status"""
        colors = {
            'available': 'green',
            'redeemed': 'blue',
            'expired': 'red'
        }
        color = colors.get(obj.status, 'black')
        return format_html(
            '<span style="color: {};">{}</span>',
            color,
            obj.get_status_display()
        )
    colored_status.short_description = 'Status'