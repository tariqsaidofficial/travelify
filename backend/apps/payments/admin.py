"""
Payments Admin Configuration
"""
from django.contrib import admin
from django.utils.html import format_html
from .models import (
    PaymentMethod, Transaction, Refund, UserPaymentMethod,
    Currency, ExchangeRate, CurrencyConversion
)


@admin.register(PaymentMethod)
class PaymentMethodAdmin(admin.ModelAdmin):
    """Admin interface for Payment Methods"""
    list_display = ('name', 'type', 'is_active', 'created_at')
    list_filter = ('type', 'is_active', 'created_at')
    search_fields = ('name', 'provider')
    ordering = ('name',)
    
    fieldsets = (
        (None, {
            'fields': ('name', 'type', 'description', 'is_active')
        }),
        ('Fees & Limits', {
            'fields': ('fixed_fee', 'percentage_fee', 'min_amount', 'max_amount'),
            'classes': ('collapse',)
        }),
        ('Metadata', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    readonly_fields = ('created_at', 'updated_at')


@admin.register(Transaction)
class TransactionAdmin(admin.ModelAdmin):
    """Admin interface for Transactions"""
    list_display = ('transaction_id', 'user', 'amount', 'currency', 'status', 'payment_method', 'created_at')
    list_filter = ('status', 'currency', 'payment_method', 'created_at')
    search_fields = ('transaction_id', 'user__username', 'user__email', 'external_transaction_id')
    ordering = ('-created_at',)
    
    fieldsets = (
        (None, {
            'fields': ('transaction_id', 'user', 'payment_method')
        }),
        ('Amount & Currency', {
            'fields': ('amount', 'currency', 'status')
        }),
        ('External References', {
            'fields': ('external_transaction_id',),
            'classes': ('collapse',)
        }),
        ('Gateway Response', {
            'fields': ('gateway_response',),
            'classes': ('collapse',)
        }),
        ('Metadata', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    readonly_fields = ('transaction_id', 'created_at', 'updated_at')
    
    def get_queryset(self, request):
        return super().get_queryset(request).select_related('user', 'payment_method')
    
    def colored_status(self, obj):
        """Display colored status"""
        colors = {
            'pending': 'orange',
            'completed': 'green',
            'failed': 'red',
            'cancelled': 'gray',
            'refunded': 'blue'
        }
        color = colors.get(obj.status, 'black')
        return format_html(
            '<span style="color: {};">{}</span>',
            color,
            obj.get_status_display()
        )
    colored_status.short_description = 'Status'


@admin.register(Refund)
class RefundAdmin(admin.ModelAdmin):
    """Admin interface for Refunds"""
    list_display = ('refund_id', 'transaction', 'amount', 'status', 'reason', 'created_at')
    list_filter = ('status', 'reason', 'created_at')
    search_fields = ('refund_id', 'transaction__transaction_id', 'external_refund_id')
    ordering = ('-created_at',)
    
    fieldsets = (
        (None, {
            'fields': ('refund_id', 'transaction', 'amount', 'reason')
        }),
        ('Status & Processing', {
            'fields': ('status', 'processed_at')
        }),
        ('External References', {
            'fields': ('external_refund_id',),
            'classes': ('collapse',)
        }),
        ('Gateway Response', {
            'fields': ('gateway_response',),
            'classes': ('collapse',)
        }),
        ('Metadata', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    readonly_fields = ('refund_id', 'processed_at', 'created_at', 'updated_at')
    
    def get_queryset(self, request):
        return super().get_queryset(request).select_related('transaction')


@admin.register(UserPaymentMethod)
class UserPaymentMethodAdmin(admin.ModelAdmin):
    """Admin interface for User Payment Methods"""
    list_display = ('user', 'payment_method', 'is_default', 'is_active', 'created_at')
    list_filter = ('payment_method', 'is_default', 'is_active', 'created_at')
    search_fields = ('user__username', 'user__email', 'payment_method__name')
    ordering = ('-created_at',)
    
    fieldsets = (
        (None, {
            'fields': ('user', 'payment_method', 'external_id')
        }),
        ('Settings', {
            'fields': ('is_default', 'is_active')
        }),
        ('Display Info', {
            'fields': ('display_name',),
            'classes': ('collapse',)
        }),
        ('Metadata', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    readonly_fields = ('created_at', 'updated_at')
    
    def get_queryset(self, request):
        return super().get_queryset(request).select_related('user', 'payment_method')


@admin.register(Currency)
class CurrencyAdmin(admin.ModelAdmin):
    """Admin interface for Currencies"""
    list_display = ('code', 'name', 'symbol', 'colored_status', 'sort_order', 'created_at')
    list_filter = ('is_active', 'is_base_currency', 'created_at')
    search_fields = ('code', 'name')
    ordering = ('sort_order', 'code')
    
    fieldsets = (
        (None, {
            'fields': ('code', 'name', 'symbol')
        }),
        ('Settings', {
            'fields': ('is_active', 'is_base_currency', 'sort_order')
        }),
        ('Display', {
            'fields': ('decimal_places',),
            'classes': ('collapse',)
        }),
        ('Metadata', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    readonly_fields = ('created_at', 'updated_at')
    
    def colored_status(self, obj):
        """Display colored status"""
        if obj.is_base_currency:
            return format_html('<span style="color: gold; font-weight: bold;">⭐ Base Currency</span>')
        elif obj.is_active:
            return format_html('<span style="color: green;">✓ Active</span>')
        else:
            return format_html('<span style="color: red;">✗ Inactive</span>')
    colored_status.short_description = 'Status'


@admin.register(ExchangeRate)
class ExchangeRateAdmin(admin.ModelAdmin):
    """Admin interface for Exchange Rates"""
    list_display = ('from_currency', 'to_currency', 'rate', 'effective_date', 'expires_at', 'colored_status')
    list_filter = ('is_active', 'effective_date', 'expires_at', 'from_currency', 'to_currency')
    search_fields = ('from_currency__code', 'to_currency__code')
    ordering = ('-effective_date', 'from_currency__code', 'to_currency__code')
    
    fieldsets = (
        (None, {
            'fields': ('from_currency', 'to_currency', 'rate')
        }),
        ('Validity Period', {
            'fields': ('expires_at', 'is_active')
        }),
        ('Rate Source', {
            'fields': ('source',),
            'classes': ('collapse',)
        }),
        ('Metadata', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    readonly_fields = ('effective_date', 'created_at', 'updated_at')
    
    def get_queryset(self, request):
        return super().get_queryset(request).select_related('from_currency', 'to_currency')
    
    def colored_status(self, obj):
        """Display colored status with expiry info"""
        if not obj.is_active:
            return format_html('<span style="color: red;">✗ Inactive</span>')
        elif obj.is_expired():
            return format_html('<span style="color: orange;">⚠ Expired</span>')
        else:
            return format_html('<span style="color: green;">✓ Active</span>')
    colored_status.short_description = 'Status'


@admin.register(CurrencyConversion)
class CurrencyConversionAdmin(admin.ModelAdmin):
    """Admin interface for Currency Conversions"""
    list_display = ('user', 'conversion_summary', 'exchange_rate', 'created_at')
    list_filter = ('from_currency', 'to_currency', 'created_at')
    search_fields = ('user__username', 'user__email', 'from_currency__code', 'to_currency__code')
    ordering = ('-created_at',)
    
    fieldsets = (
        (None, {
            'fields': ('user', 'from_currency', 'to_currency')
        }),
        ('Conversion Details', {
            'fields': ('from_amount', 'to_amount', 'exchange_rate')
        }),
        ('Metadata', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    readonly_fields = ('created_at', 'updated_at')
    
    def get_queryset(self, request):
        return super().get_queryset(request).select_related('user', 'from_currency', 'to_currency')
    
    def conversion_summary(self, obj):
        """Display conversion summary"""
        return format_html(
            '{} {} → {} {}',
            obj.from_amount,
            obj.from_currency.code,
            obj.to_amount,
            obj.to_currency.code
        )
    conversion_summary.short_description = 'Conversion'