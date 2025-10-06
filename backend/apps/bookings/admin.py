"""
Bookings Admin - Django admin configuration for booking models
"""
from django.contrib import admin
from django.utils.html import format_html
from django.utils.translation import gettext_lazy as _
from django.urls import reverse
from django.utils.safestring import mark_safe
from .models import Booking, BookingGuest, BookingHistory


class BookingGuestInline(admin.TabularInline):
    """
    Inline admin for booking guests
    """
    model = BookingGuest
    extra = 0
    fields = ('first_name', 'last_name', 'email', 'phone', 'age_group', 'special_needs')
    readonly_fields = ('created_at', 'updated_at')


class BookingHistoryInline(admin.TabularInline):
    """
    Inline admin for booking history
    """
    model = BookingHistory
    extra = 0
    fields = ('previous_status', 'new_status', 'changed_by', 'reason', 'created_at')
    readonly_fields = ('created_at',)


@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    """
    Admin configuration for Booking model
    """
    list_display = (
        'booking_number', 'guest_name', 'hotel_name', 'room_type_name',
        'check_in_date', 'check_out_date', 'num_guests', 'num_rooms',
        'total_amount', 'status_badge', 'payment_status_badge', 'created_at'
    )
    
    list_filter = (
        'status', 'payment_status', 'created_at', 'check_in_date',
        'hotel', 'room_type', 'num_guests', 'num_rooms'
    )
    
    search_fields = (
        'booking_number', 'guest_name', 'guest_email', 'guest_phone',
        'hotel__name', 'room_type__name', 'user__email', 'user__first_name',
        'user__last_name'
    )
    
    readonly_fields = (
        'id', 'booking_number', 'created_at', 'updated_at',
        'loyalty_points_earned', 'cancelled_at'
    )
    
    fieldsets = (
        (_('Booking Information'), {
            'fields': (
                'id', 'booking_number', 'user', 'hotel', 'room_type',
                'status', 'payment_status'
            )
        }),
        (_('Dates & Guests'), {
            'fields': (
                'check_in_date', 'check_out_date', 'num_guests', 'num_rooms'
            )
        }),
        (_('Pricing'), {
            'fields': (
                'room_rate', 'total_amount', 'commission_amount',
                'taxes_amount', 'discount_amount'
            )
        }),
        (_('Guest Information'), {
            'fields': (
                'guest_name', 'guest_email', 'guest_phone', 'special_requests'
            )
        }),
        (_('Loyalty & Points'), {
            'fields': (
                'loyalty_points_earned', 'loyalty_points_used'
            )
        }),
        (_('Cancellation'), {
            'fields': (
                'cancelled_at', 'cancellation_reason'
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
    
    inlines = [BookingGuestInline, BookingHistoryInline]
    
    actions = ['confirm_bookings', 'cancel_bookings', 'mark_as_completed']
    
    def hotel_name(self, obj):
        """Display hotel name with link"""
        if obj.hotel:
            url = reverse('admin:hotels_hotel_change', args=[obj.hotel.pk])
            return format_html('<a href="{}">{}</a>', url, obj.hotel.name)
        return '-'
    hotel_name.short_description = _('Hotel')
    hotel_name.admin_order_field = 'hotel__name'
    
    def room_type_name(self, obj):
        """Display room type name"""
        return obj.room_type.name if obj.room_type else '-'
    room_type_name.short_description = _('Room Type')
    room_type_name.admin_order_field = 'room_type__name'
    
    def status_badge(self, obj):
        """Display status with colored badge"""
        colors = {
            'PENDING': 'orange',
            'CONFIRMED': 'green',
            'CANCELLED': 'red',
            'COMPLETED': 'blue',
            'NO_SHOW': 'gray',
        }
        color = colors.get(obj.status, 'gray')
        return format_html(
            '<span style="color: {}; font-weight: bold;">{}</span>',
            color, obj.get_status_display()
        )
    status_badge.short_description = _('Status')
    status_badge.admin_order_field = 'status'
    
    def payment_status_badge(self, obj):
        """Display payment status with colored badge"""
        colors = {
            'PENDING': 'orange',
            'PAID': 'green',
            'PARTIALLY_PAID': 'yellow',
            'REFUNDED': 'blue',
            'FAILED': 'red',
        }
        color = colors.get(obj.payment_status, 'gray')
        return format_html(
            '<span style="color: {}; font-weight: bold;">{}</span>',
            color, obj.get_payment_status_display()
        )
    payment_status_badge.short_description = _('Payment Status')
    payment_status_badge.admin_order_field = 'payment_status'
    
    def confirm_bookings(self, request, queryset):
        """Bulk action to confirm bookings"""
        confirmed_count = 0
        for booking in queryset:
            if booking.status == Booking.Status.PENDING:
                booking.confirm_booking()
                confirmed_count += 1
        
        self.message_user(
            request,
            _('Successfully confirmed {} booking(s).').format(confirmed_count)
        )
    confirm_bookings.short_description = _('Confirm selected bookings')
    
    def cancel_bookings(self, request, queryset):
        """Bulk action to cancel bookings"""
        cancelled_count = 0
        for booking in queryset:
            if booking.can_cancel():
                booking.cancel_booking(reason="Cancelled by admin")
                cancelled_count += 1
        
        self.message_user(
            request,
            _('Successfully cancelled {} booking(s).').format(cancelled_count)
        )
    cancel_bookings.short_description = _('Cancel selected bookings')
    
    def mark_as_completed(self, request, queryset):
        """Bulk action to mark bookings as completed"""
        updated = queryset.filter(
            status__in=[Booking.Status.CONFIRMED]
        ).update(status=Booking.Status.COMPLETED)
        
        self.message_user(
            request,
            _('Successfully marked {} booking(s) as completed.').format(updated)
        )
    mark_as_completed.short_description = _('Mark selected bookings as completed')


@admin.register(BookingGuest)
class BookingGuestAdmin(admin.ModelAdmin):
    """
    Admin configuration for BookingGuest model
    """
    list_display = (
        'get_full_name', 'booking_number', 'email', 'phone',
        'age_group', 'created_at'
    )
    
    list_filter = ('age_group', 'created_at', 'booking__hotel')
    
    search_fields = (
        'first_name', 'last_name', 'email', 'phone',
        'booking__booking_number', 'booking__guest_name'
    )
    
    readonly_fields = ('id', 'created_at', 'updated_at')
    
    def booking_number(self, obj):
        """Display booking number with link"""
        url = reverse('admin:bookings_booking_change', args=[obj.booking.pk])
        return format_html('<a href="{}">{}</a>', url, obj.booking.booking_number)
    booking_number.short_description = _('Booking')
    booking_number.admin_order_field = 'booking__booking_number'


@admin.register(BookingHistory)
class BookingHistoryAdmin(admin.ModelAdmin):
    """
    Admin configuration for BookingHistory model
    """
    list_display = (
        'booking_number', 'status_change', 'changed_by', 'created_at'
    )
    
    list_filter = (
        'previous_status', 'new_status', 'created_at', 'changed_by'
    )
    
    search_fields = (
        'booking__booking_number', 'reason', 'notes',
        'changed_by__email', 'changed_by__first_name', 'changed_by__last_name'
    )
    
    readonly_fields = ('id', 'created_at')
    
    def booking_number(self, obj):
        """Display booking number with link"""
        url = reverse('admin:bookings_booking_change', args=[obj.booking.pk])
        return format_html('<a href="{}">{}</a>', url, obj.booking.booking_number)
    booking_number.short_description = _('Booking')
    booking_number.admin_order_field = 'booking__booking_number'
    
    def status_change(self, obj):
        """Display status change"""
        return f"{obj.get_previous_status_display()} → {obj.get_new_status_display()}"
    status_change.short_description = _('Status Change')
