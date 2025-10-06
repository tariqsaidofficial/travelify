"""
Commerce Admin Configuration
"""
from django.contrib import admin
from django.utils.html import format_html
from .models import ProductCategory, DigitalProduct, Order, OrderItem, ProductReview


@admin.register(ProductCategory)
class ProductCategoryAdmin(admin.ModelAdmin):
    """Admin interface for Product Categories"""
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


@admin.register(DigitalProduct)
class DigitalProductAdmin(admin.ModelAdmin):
    """Admin interface for Digital Products"""
    list_display = ('name', 'category', 'price', 'seller', 'stock_quantity', 'status', 'created_at')
    list_filter = ('category', 'status', 'seller', 'created_at')
    search_fields = ('name', 'description', 'seller__username')
    ordering = ('-created_at',)
    
    fieldsets = (
        (None, {
            'fields': ('name', 'description', 'category', 'seller', 'product_type')
        }),
        ('Pricing & Stock', {
            'fields': ('price', 'discount_price', 'stock_quantity', 'unlimited_stock')
        }),
        ('Status', {
            'fields': ('status', 'is_featured')
        }),
        ('Media', {
            'fields': ('images', 'download_files', 'preview_url'),
            'classes': ('collapse',)
        }),
        ('Metadata', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    readonly_fields = ('created_at', 'updated_at')
    
    def get_queryset(self, request):
        return super().get_queryset(request).select_related('category', 'seller')


class OrderItemInline(admin.TabularInline):
    """Inline for Order Items"""
    model = OrderItem
    extra = 0
    readonly_fields = ('unit_price', 'total_price')
    
    def get_queryset(self, request):
        return super().get_queryset(request).select_related('product')


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    """Admin interface for Orders"""
    list_display = ('order_number', 'user', 'status', 'total_amount', 'created_at')
    list_filter = ('status', 'created_at')
    search_fields = ('order_number', 'user__username', 'user__email')
    ordering = ('-created_at',)
    inlines = [OrderItemInline]
    
    fieldsets = (
        (None, {
            'fields': ('order_number', 'user', 'status')
        }),
        ('Pricing', {
            'fields': ('total_amount',)
        }),
        ('Metadata', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    readonly_fields = ('order_number', 'total_amount', 'created_at', 'updated_at')
    
    def get_queryset(self, request):
        return super().get_queryset(request).select_related('user')


@admin.register(ProductReview)
class ProductReviewAdmin(admin.ModelAdmin):
    """Admin interface for Product Reviews"""
    list_display = ('product', 'user', 'rating', 'is_verified', 'created_at')
    list_filter = ('rating', 'is_verified', 'created_at')
    search_fields = ('product__name', 'user__username', 'comment')
    ordering = ('-created_at',)
    
    fieldsets = (
        (None, {
            'fields': ('product', 'user', 'rating', 'comment')
        }),
        ('Status', {
            'fields': ('is_verified',)
        }),
        ('Metadata', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    readonly_fields = ('created_at', 'updated_at')
    
    def get_queryset(self, request):
        return super().get_queryset(request).select_related('product', 'user')