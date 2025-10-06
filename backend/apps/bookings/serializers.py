"""
Bookings Serializers - API serializers for booking models
"""
from datetime import datetime, date
from rest_framework import serializers
from django.utils.translation import gettext_lazy as _
from django.contrib.auth import get_user_model
from .models import Booking, BookingGuest, BookingHistory

User = get_user_model()


class BookingGuestSerializer(serializers.ModelSerializer):
    """
    Serializer for booking guest information
    """
    full_name = serializers.CharField(source='get_full_name', read_only=True)
    
    class Meta:
        model = BookingGuest
        fields = [
            'id', 'first_name', 'last_name', 'full_name', 'email', 
            'phone', 'age_group', 'special_needs'
        ]
        read_only_fields = ['id']


class BookingHistorySerializer(serializers.ModelSerializer):
    """
    Serializer for booking history
    """
    changed_by_name = serializers.CharField(
        source='changed_by.get_full_name', 
        read_only=True
    )
    previous_status_display = serializers.CharField(
        source='get_previous_status_display', 
        read_only=True
    )
    new_status_display = serializers.CharField(
        source='get_new_status_display', 
        read_only=True
    )
    
    class Meta:
        model = BookingHistory
        fields = [
            'id', 'previous_status', 'new_status', 'previous_status_display',
            'new_status_display', 'changed_by', 'changed_by_name', 'reason',
            'notes', 'created_at'
        ]
        read_only_fields = ['id', 'created_at']


class BookingListSerializer(serializers.ModelSerializer):
    """
    Lightweight serializer for booking list views
    """
    hotel_name = serializers.CharField(source='hotel.name', read_only=True)
    room_type_name = serializers.CharField(source='room_type.name', read_only=True)
    status_display = serializers.CharField(source='get_status_display', read_only=True)
    payment_status_display = serializers.CharField(
        source='get_payment_status_display', 
        read_only=True
    )
    nights = serializers.SerializerMethodField()
    can_cancel = serializers.SerializerMethodField()
    
    class Meta:
        model = Booking
        fields = [
            'id', 'booking_number', 'hotel_name', 'room_type_name',
            'check_in_date', 'check_out_date', 'nights', 'num_guests',
            'num_rooms', 'total_amount', 'status', 'status_display',
            'payment_status', 'payment_status_display', 'can_cancel',
            'created_at'
        ]
        read_only_fields = ['id', 'booking_number', 'created_at']
    
    def get_nights(self, obj):
        """Calculate number of nights"""
        return obj.calculate_nights()
    
    def get_can_cancel(self, obj):
        """Check if booking can be cancelled"""
        return obj.can_cancel()


class BookingDetailSerializer(serializers.ModelSerializer):
    """
    Detailed serializer for booking detail views
    """
    hotel_name = serializers.CharField(source='hotel.name', read_only=True)
    hotel_address = serializers.CharField(source='hotel.address', read_only=True)
    hotel_city = serializers.CharField(source='hotel.city', read_only=True)
    hotel_country = serializers.CharField(source='hotel.country', read_only=True)
    hotel_rating = serializers.DecimalField(
        source='hotel.rating', 
        max_digits=3, 
        decimal_places=1, 
        read_only=True
    )
    
    room_type_name = serializers.CharField(source='room_type.name', read_only=True)
    room_type_description = serializers.CharField(
        source='room_type.description', 
        read_only=True
    )
    room_type_max_occupancy = serializers.IntegerField(
        source='room_type.max_occupancy', 
        read_only=True
    )
    
    status_display = serializers.CharField(source='get_status_display', read_only=True)
    payment_status_display = serializers.CharField(
        source='get_payment_status_display', 
        read_only=True
    )
    
    user_name = serializers.CharField(source='user.get_full_name', read_only=True)
    user_email = serializers.CharField(source='user.email', read_only=True)
    
    nights = serializers.SerializerMethodField()
    subtotal = serializers.SerializerMethodField()
    can_cancel = serializers.SerializerMethodField()
    is_past_checkout = serializers.SerializerMethodField()
    
    guests = BookingGuestSerializer(many=True, read_only=True)
    history = BookingHistorySerializer(many=True, read_only=True)
    
    class Meta:
        model = Booking
        fields = [
            'id', 'booking_number', 'user', 'user_name', 'user_email',
            'hotel', 'hotel_name', 'hotel_address', 'hotel_city', 
            'hotel_country', 'hotel_rating', 'room_type', 'room_type_name',
            'room_type_description', 'room_type_max_occupancy',
            'check_in_date', 'check_out_date', 'nights', 'num_guests',
            'num_rooms', 'room_rate', 'subtotal', 'total_amount',
            'commission_amount', 'taxes_amount', 'discount_amount',
            'status', 'status_display', 'payment_status', 
            'payment_status_display', 'special_requests',
            'guest_name', 'guest_email', 'guest_phone',
            'cancelled_at', 'cancellation_reason',
            'loyalty_points_earned', 'loyalty_points_used',
            'can_cancel', 'is_past_checkout', 'guests', 'history',
            'created_at', 'updated_at'
        ]
        read_only_fields = [
            'id', 'booking_number', 'loyalty_points_earned', 
            'cancelled_at', 'created_at', 'updated_at'
        ]
    
    def get_nights(self, obj):
        """Calculate number of nights"""
        return obj.calculate_nights()
    
    def get_subtotal(self, obj):
        """Calculate subtotal before taxes and discounts"""
        return obj.room_rate * obj.calculate_nights() * obj.num_rooms
    
    def get_can_cancel(self, obj):
        """Check if booking can be cancelled"""
        return obj.can_cancel()
    
    def get_is_past_checkout(self, obj):
        """Check if booking is past checkout date"""
        return obj.is_past_checkout()


class BookingCreateSerializer(serializers.ModelSerializer):
    """
    Serializer for creating new bookings
    """
    guests = BookingGuestSerializer(many=True, required=False)
    
    class Meta:
        model = Booking
        fields = [
            'hotel', 'room_type', 'check_in_date', 'check_out_date',
            'num_guests', 'num_rooms', 'special_requests',
            'guest_name', 'guest_email', 'guest_phone',
            'loyalty_points_used', 'guests'
        ]
    
    def validate(self, data):
        """
        Validate booking data
        """
        check_in = data.get('check_in_date')
        check_out = data.get('check_out_date')
        
        # Validate dates
        if check_in and check_out:
            if check_in >= check_out:
                raise serializers.ValidationError({
                    'check_out_date': _('Check-out date must be after check-in date.')
                })
            
            if check_in < date.today():
                raise serializers.ValidationError({
                    'check_in_date': _('Check-in date cannot be in the past.')
                })
            
            # Check maximum stay duration (e.g., 30 days)
            nights = (check_out - check_in).days
            if nights > 30:
                raise serializers.ValidationError({
                    'check_out_date': _('Maximum stay duration is 30 nights.')
                })
        
        # Validate guest count
        num_guests = data.get('num_guests', 1)
        room_type = data.get('room_type')
        num_rooms = data.get('num_rooms', 1)
        
        if room_type and num_guests > (room_type.max_occupancy * num_rooms):
            raise serializers.ValidationError({
                'num_guests': _(
                    'Number of guests exceeds room capacity. '
                    'Maximum capacity: {} guests.'
                ).format(room_type.max_occupancy * num_rooms)
            })
        
        # Validate loyalty points usage
        user = self.context['request'].user
        loyalty_points_used = data.get('loyalty_points_used', 0)
        
        if loyalty_points_used > user.loyalty_points:
            raise serializers.ValidationError({
                'loyalty_points_used': _(
                    'Insufficient loyalty points. Available: {}'
                ).format(user.loyalty_points)
            })
        
        return data
    
    def validate_room_availability(self, hotel, room_type, check_in, check_out, num_rooms):
        """
        Check room availability for the given dates
        """
        # Get existing bookings that overlap with requested dates
        overlapping_bookings = Booking.objects.filter(
            hotel=hotel,
            room_type=room_type,
            status__in=[Booking.Status.PENDING, Booking.Status.CONFIRMED],
            check_in_date__lt=check_out,
            check_out_date__gt=check_in
        )
        
        # Calculate total rooms booked
        total_booked_rooms = sum(booking.num_rooms for booking in overlapping_bookings)
        
        # Check if enough rooms are available
        available_rooms = room_type.total_rooms - total_booked_rooms
        
        if num_rooms > available_rooms:
            raise serializers.ValidationError({
                'num_rooms': _(
                    'Only {} room(s) available for selected dates.'
                ).format(available_rooms)
            })
    
    def create(self, validated_data):
        """
        Create booking with guests
        """
        guests_data = validated_data.pop('guests', [])
        user = self.context['request'].user
        
        # Set user
        validated_data['user'] = user
        
        # Calculate pricing
        hotel = validated_data['hotel']
        room_type = validated_data['room_type']
        check_in = validated_data['check_in_date']
        check_out = validated_data['check_out_date']
        num_rooms = validated_data['num_rooms']
        
        # Validate room availability
        self.validate_room_availability(hotel, room_type, check_in, check_out, num_rooms)
        
        # Calculate pricing
        nights = (check_out - check_in).days
        validated_data['room_rate'] = room_type.base_price
        
        subtotal = room_type.base_price * nights * num_rooms
        
        # Apply loyalty points discount
        loyalty_points_used = validated_data.get('loyalty_points_used', 0)
        loyalty_discount = loyalty_points_used * 0.01  # 1 point = 0.01 currency unit
        
        # Calculate taxes (example: 10%)
        taxes = subtotal * 0.10
        
        # Calculate total
        total = subtotal + taxes - loyalty_discount
        
        validated_data['total_amount'] = max(total, 0)
        validated_data['taxes_amount'] = taxes
        validated_data['discount_amount'] = loyalty_discount
        validated_data['commission_amount'] = subtotal * 0.05  # 5% commission
        
        # Create booking
        booking = Booking.objects.create(**validated_data)
        
        # Create guests
        for guest_data in guests_data:
            BookingGuest.objects.create(booking=booking, **guest_data)
        
        # Deduct loyalty points from user
        if loyalty_points_used > 0:
            user.deduct_loyalty_points(loyalty_points_used)
        
        return booking


class BookingUpdateSerializer(serializers.ModelSerializer):
    """
    Serializer for updating existing bookings
    """
    class Meta:
        model = Booking
        fields = [
            'special_requests', 'guest_name', 'guest_email', 'guest_phone'
        ]
    
    def validate(self, data):
        """
        Validate update data
        """
        booking = self.instance
        
        # Only allow updates for pending or confirmed bookings
        if booking.status not in [Booking.Status.PENDING, Booking.Status.CONFIRMED]:
            raise serializers.ValidationError(
                _('Cannot update booking with status: {}').format(
                    booking.get_status_display()
                )
            )
        
        return data


class BookingCancelSerializer(serializers.Serializer):
    """
    Serializer for booking cancellation
    """
    reason = serializers.CharField(
        max_length=500,
        required=False,
        help_text=_("Reason for cancellation")
    )
    
    def validate(self, data):
        """
        Validate cancellation request
        """
        booking = self.context['booking']
        
        if not booking.can_cancel():
            raise serializers.ValidationError(
                _('This booking cannot be cancelled.')
            )
        
        return data
