"""
Hotels Admin - Django admin configuration for hotel models
"""
from django.contrib import admin
from django.utils.html import format_html
from django.utils.translation import gettext_lazy as _
from django.urls import reverse
from django.utils.safestring import mark_safe
from .models import HotelAmenity, Hotel, RoomType, Availability, Review, Favorite


class RoomTypeInline(admin.TabularInline):
    """
    Inline admin for room types
    """
    model = RoomType
    extra = 0
    fields = ('name', 'capacity', 'base_price', 'quantity', 'is_available')
    readonly_fields = ('created_at', 'updated_at')


class AvailabilityInline(admin.TabularInline):
    """
    Inline admin for room availability
    """
    model = Availability
    extra = 0
    fields = ('date', 'available_rooms', 'price', 'min_stay', 'is_blocked')
    readonly_fields = ('created_at', 'updated_at')


@admin.register(HotelAmenity)
class HotelAmenityAdmin(admin.ModelAdmin):
    """
    Admin configuration for HotelAmenity model
    """
    list_display = ('name', 'category', 'icon', 'is_active', 'description')
    list_filter = ('category', 'is_active')
    search_fields = ('name', 'description')
    readonly_fields = ('id',)
    
    fieldsets = (
        (_('Basic Information'), {
            'fields': ('id', 'name', 'category', 'icon', 'is_active')
        }),
        (_('Description'), {
            'fields': ('description',)
        }),
    )


@admin.register(Hotel)
class HotelAdmin(admin.ModelAdmin):
    """
    Admin configuration for Hotel model
    """
    list_display = (
        'name', 'city', 'country', 'owner_name', 'status_badge', 
        'rating_display', 'total_reviews', 'created_at'
    )
    
    list_filter = (
        'status', 'city', 'country', 'created_at', 'rating_avg'
    )
    
    search_fields = (
        'name', 'description', 'address', 'city', 'country',
        'owner__first_name', 'owner__last_name', 'owner__email'
    )
    
    readonly_fields = (
        'id', 'rating_avg', 'total_reviews', 'created_at', 'updated_at'
    )
    
    fieldsets = (
        (_('Basic Information'), {
            'fields': (
                'id', 'name', 'description', 'owner', 'status'
            )
        }),
        (_('Location'), {
            'fields': (
                'address', 'city', 'country', 'location_lat', 'location_lng'
            )
        }),
        (_('Contact Information'), {
            'fields': (
                'phone', 'email', 'website'
            )
        }),
        (_('Check-in/out Times'), {
            'fields': (
                'check_in_time', 'check_out_time'
            )
        }),
        (_('Rating & Reviews'), {
            'fields': (
                'rating_avg', 'total_reviews'
            ),
            'classes': ('collapse',)
        }),
        (_('Media & Amenities'), {
            'fields': (
                'amenities', 'images', 'policies'
            ),
            'classes': ('collapse',)
        }),
        (_('Timestamps'), {
            'fields': (
                'created_at', 'updated_at'
            ),
            'classes': ('collapse',)
        }),
    )
    
    inlines = [RoomTypeInline]
    
    actions = ['activate_hotels', 'deactivate_hotels', 'suspend_hotels']
    
    def owner_name(self, obj):
        """Display owner name with link"""
        if obj.owner:
            url = reverse('admin:accounts_user_change', args=[obj.owner.pk])
            return format_html('<a href="{}">{}</a>', url, obj.owner.get_full_name())
        return '-'
    owner_name.short_description = _('Owner')
    owner_name.admin_order_field = 'owner__first_name'
    
    def status_badge(self, obj):
        """Display status with colored badge"""
        colors = {
            'PENDING': 'orange',
            'ACTIVE': 'green',
            'INACTIVE': 'gray',
            'SUSPENDED': 'red',
        }
        color = colors.get(obj.status, 'gray')
        return format_html(
            '<span style="color: {}; font-weight: bold;">{}</span>',
            color, obj.get_status_display()
        )
    status_badge.short_description = _('Status')
    status_badge.admin_order_field = 'status'
    
    def rating_display(self, obj):
        """Display rating with stars"""
        if obj.rating_avg > 0:
            stars = '★' * int(obj.rating_avg) + '☆' * (5 - int(obj.rating_avg))
            return format_html(
                '<span title="{}">{} ({})</span>',
                f'{obj.rating_avg}/5.0', stars, obj.rating_avg
            )
        return '-'
    rating_display.short_description = _('Rating')
    rating_display.admin_order_field = 'rating_avg'
    
    def activate_hotels(self, request, queryset):
        """Bulk action to activate hotels"""
        updated = queryset.update(status=Hotel.Status.ACTIVE)
        self.message_user(
            request,
            _('Successfully activated {} hotel(s).').format(updated)
        )
    activate_hotels.short_description = _('Activate selected hotels')
    
    def deactivate_hotels(self, request, queryset):
        """Bulk action to deactivate hotels"""
        updated = queryset.update(status=Hotel.Status.INACTIVE)
        self.message_user(
            request,
            _('Successfully deactivated {} hotel(s).').format(updated)
        )
    deactivate_hotels.short_description = _('Deactivate selected hotels')
    
    def suspend_hotels(self, request, queryset):
        """Bulk action to suspend hotels"""
        updated = queryset.update(status=Hotel.Status.SUSPENDED)
        self.message_user(
            request,
            _('Successfully suspended {} hotel(s).').format(updated)
        )
    suspend_hotels.short_description = _('Suspend selected hotels')


@admin.register(RoomType)
class RoomTypeAdmin(admin.ModelAdmin):
    """
    Admin configuration for RoomType model
    """
    list_display = (
        'name', 'hotel_name', 'capacity', 'base_price', 'quantity',
        'is_available', 'created_at'
    )
    
    list_filter = (
        'is_available', 'capacity', 'bed_type', 'hotel__city', 'created_at'
    )
    
    search_fields = (
        'name', 'description', 'hotel__name', 'bed_type'
    )
    
    readonly_fields = ('id', 'created_at', 'updated_at')
    
    fieldsets = (
        (_('Basic Information'), {
            'fields': (
                'id', 'hotel', 'name', 'description', 'is_available'
            )
        }),
        (_('Room Details'), {
            'fields': (
                'capacity', 'size_sqm', 'bed_type', 'quantity'
            )
        }),
        (_('Pricing'), {
            'fields': (
                'base_price',
            )
        }),
        (_('Media & Amenities'), {
            'fields': (
                'images', 'amenities'
            ),
            'classes': ('collapse',)
        }),
        (_('Timestamps'), {
            'fields': (
                'created_at', 'updated_at'
            ),
            'classes': ('collapse',)
        }),
    )
    
    inlines = [AvailabilityInline]
    
    def hotel_name(self, obj):
        """Display hotel name with link"""
        if obj.hotel:
            url = reverse('admin:hotels_hotel_change', args=[obj.hotel.pk])
            return format_html('<a href="{}">{}</a>', url, obj.hotel.name)
        return '-'
    hotel_name.short_description = _('Hotel')
    hotel_name.admin_order_field = 'hotel__name'


@admin.register(Availability)
class AvailabilityAdmin(admin.ModelAdmin):
    """
    Admin configuration for Availability model
    """
    list_display = (
        'room_type_name', 'date', 'available_rooms', 'price',
        'min_stay', 'is_blocked_badge', 'created_at'
    )
    
    list_filter = (
        'is_blocked', 'date', 'min_stay', 'room_type__hotel'
    )
    
    search_fields = (
        'room_type__name', 'room_type__hotel__name'
    )
    
    readonly_fields = ('id', 'created_at', 'updated_at')
    
    date_hierarchy = 'date'
    
    def room_type_name(self, obj):
        """Display room type name with link"""
        if obj.room_type:
            url = reverse('admin:hotels_roomtype_change', args=[obj.room_type.pk])
            return format_html('<a href="{}">{}</a>', url, obj.room_type.name)
        return '-'
    room_type_name.short_description = _('Room Type')
    room_type_name.admin_order_field = 'room_type__name'
    
    def is_blocked_badge(self, obj):
        """Display blocked status with badge"""
        if obj.is_blocked:
            return format_html(
                '<span style="color: red; font-weight: bold;">Blocked</span>'
            )
        return format_html(
            '<span style="color: green; font-weight: bold;">Available</span>'
        )
    is_blocked_badge.short_description = _('Status')
    is_blocked_badge.admin_order_field = 'is_blocked'


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    """
    Admin configuration for Review model
    """
    list_display = (
        'hotel_name', 'user_name', 'rating_stars', 'title',
        'is_verified_badge', 'is_featured', 'created_at'
    )
    
    list_filter = (
        'rating', 'is_verified', 'is_featured', 'created_at',
        'hotel__city', 'hotel__country'
    )
    
    search_fields = (
        'title', 'comment', 'hotel__name', 'user__first_name',
        'user__last_name', 'user__email'
    )
    
    readonly_fields = ('id', 'created_at', 'updated_at')
    
    fieldsets = (
        (_('Review Information'), {
            'fields': (
                'id', 'hotel', 'user', 'rating', 'title', 'comment'
            )
        }),
        (_('Detailed Ratings'), {
            'fields': (
                'cleanliness_rating', 'service_rating', 'location_rating',
                'value_rating'
            ),
            'classes': ('collapse',)
        }),
        (_('Status'), {
            'fields': (
                'is_verified', 'is_featured'
            )
        }),
        (_('Hotel Response'), {
            'fields': (
                'hotel_response', 'hotel_response_date'
            ),
            'classes': ('collapse',)
        }),
        (_('Timestamps'), {
            'fields': (
                'created_at', 'updated_at'
            ),
            'classes': ('collapse',)
        }),
    )
    
    actions = ['verify_reviews', 'unverify_reviews', 'feature_reviews']
    
    def hotel_name(self, obj):
        """Display hotel name with link"""
        if obj.hotel:
            url = reverse('admin:hotels_hotel_change', args=[obj.hotel.pk])
            return format_html('<a href="{}">{}</a>', url, obj.hotel.name)
        return '-'
    hotel_name.short_description = _('Hotel')
    hotel_name.admin_order_field = 'hotel__name'
    
    def user_name(self, obj):
        """Display user name with link"""
        if obj.user:
            url = reverse('admin:accounts_user_change', args=[obj.user.pk])
            return format_html('<a href="{}">{}</a>', url, obj.user.get_full_name())
        return '-'
    user_name.short_description = _('User')
    user_name.admin_order_field = 'user__first_name'
    
    def rating_stars(self, obj):
        """Display rating with stars"""
        stars = '★' * obj.rating + '☆' * (5 - obj.rating)
        return format_html(
            '<span title="{}/5">{}</span>',
            obj.rating, stars
        )
    rating_stars.short_description = _('Rating')
    rating_stars.admin_order_field = 'rating'
    
    def is_verified_badge(self, obj):
        """Display verification status with badge"""
        if obj.is_verified:
            return format_html(
                '<span style="color: green; font-weight: bold;">✓ Verified</span>'
            )
        return format_html(
            '<span style="color: orange; font-weight: bold;">⚠ Pending</span>'
        )
    is_verified_badge.short_description = _('Verified')
    is_verified_badge.admin_order_field = 'is_verified'
    
    def verify_reviews(self, request, queryset):
        """Bulk action to verify reviews"""
        updated = queryset.update(is_verified=True)
        
        # Recalculate hotel ratings
        hotels = set(review.hotel for review in queryset)
        for hotel in hotels:
            hotel.calculate_rating()
        
        self.message_user(
            request,
            _('Successfully verified {} review(s).').format(updated)
        )
    verify_reviews.short_description = _('Verify selected reviews')
    
    def unverify_reviews(self, request, queryset):
        """Bulk action to unverify reviews"""
        updated = queryset.update(is_verified=False)
        
        # Recalculate hotel ratings
        hotels = set(review.hotel for review in queryset)
        for hotel in hotels:
            hotel.calculate_rating()
        
        self.message_user(
            request,
            _('Successfully unverified {} review(s).').format(updated)
        )
    unverify_reviews.short_description = _('Unverify selected reviews')
    
    def feature_reviews(self, request, queryset):
        """Bulk action to feature reviews"""
        updated = queryset.update(is_featured=True)
        self.message_user(
            request,
            _('Successfully featured {} review(s).').format(updated)
        )
    feature_reviews.short_description = _('Feature selected reviews')


@admin.register(Favorite)
class FavoriteAdmin(admin.ModelAdmin):
    """
    Admin configuration for Favorite model
    """
    list_display = (
        'user_name', 'hotel_name', 'hotel_city', 'created_at'
    )
    
    list_filter = (
        'created_at', 'hotel__city', 'hotel__country'
    )
    
    search_fields = (
        'user__first_name', 'user__last_name', 'user__email',
        'hotel__name', 'hotel__city'
    )
    
    readonly_fields = ('id', 'created_at')
    
    def user_name(self, obj):
        """Display user name with link"""
        if obj.user:
            url = reverse('admin:accounts_user_change', args=[obj.user.pk])
            return format_html('<a href="{}">{}</a>', url, obj.user.get_full_name())
        return '-'
    user_name.short_description = _('User')
    user_name.admin_order_field = 'user__first_name'
    
    def hotel_name(self, obj):
        """Display hotel name with link"""
        if obj.hotel:
            url = reverse('admin:hotels_hotel_change', args=[obj.hotel.pk])
            return format_html('<a href="{}">{}</a>', url, obj.hotel.name)
        return '-'
    hotel_name.short_description = _('Hotel')
    hotel_name.admin_order_field = 'hotel__name'
    
    def hotel_city(self, obj):
        """Display hotel city"""
        return obj.hotel.city if obj.hotel else '-'
    hotel_city.short_description = _('City')
    hotel_city.admin_order_field = 'hotel__city'
