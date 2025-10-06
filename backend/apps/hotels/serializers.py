"""
Hotels Serializers - API serializers for hotel models
"""
from rest_framework import serializers
from django.utils.translation import gettext_lazy as _
from django.contrib.auth import get_user_model
from .models import HotelAmenity, Hotel, RoomType, Availability, Review, Favorite

User = get_user_model()


class HotelAmenitySerializer(serializers.ModelSerializer):
    """
    Serializer for hotel amenities
    """
    class Meta:
        model = HotelAmenity
        fields = ['id', 'name', 'icon', 'category', 'description']


class AvailabilitySerializer(serializers.ModelSerializer):
    """
    Serializer for room availability
    """
    class Meta:
        model = Availability
        fields = [
            'id', 'date', 'available_rooms', 'price', 'min_stay', 'is_blocked'
        ]
        read_only_fields = ['id']


class RoomTypeListSerializer(serializers.ModelSerializer):
    """
    Lightweight serializer for room types in lists
    """
    hotel_name = serializers.CharField(source='hotel.name', read_only=True)
    
    class Meta:
        model = RoomType
        fields = [
            'id', 'hotel', 'hotel_name', 'name', 'capacity', 'base_price',
            'size_sqm', 'bed_type', 'is_available', 'quantity'
        ]
        read_only_fields = ['id', 'hotel_name']


class RoomTypeDetailSerializer(serializers.ModelSerializer):
    """
    Detailed serializer for room types
    """
    hotel_name = serializers.CharField(source='hotel.name', read_only=True)
    availabilities = AvailabilitySerializer(many=True, read_only=True)
    
    class Meta:
        model = RoomType
        fields = [
            'id', 'hotel', 'hotel_name', 'name', 'description', 'capacity',
            'base_price', 'size_sqm', 'bed_type', 'is_available', 'quantity',
            'images', 'amenities', 'availabilities', 'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'hotel_name', 'created_at', 'updated_at']


class ReviewSerializer(serializers.ModelSerializer):
    """
    Serializer for hotel reviews
    """
    user_name = serializers.CharField(source='user.get_full_name', read_only=True)
    hotel_name = serializers.CharField(source='hotel.name', read_only=True)
    
    class Meta:
        model = Review
        fields = [
            'id', 'hotel', 'hotel_name', 'user', 'user_name', 'rating',
            'title', 'comment', 'cleanliness_rating', 'service_rating',
            'location_rating', 'value_rating', 'is_verified', 'is_featured',
            'hotel_response', 'hotel_response_date', 'created_at'
        ]
        read_only_fields = [
            'id', 'user', 'hotel_name', 'user_name', 'is_verified',
            'is_featured', 'hotel_response', 'hotel_response_date', 'created_at'
        ]
    
    def validate_rating(self, value):
        """Validate rating is between 1 and 5"""
        if not (1 <= value <= 5):
            raise serializers.ValidationError(_('Rating must be between 1 and 5'))
        return value
    
    def validate(self, data):
        """Validate detailed ratings if provided"""
        detailed_ratings = [
            'cleanliness_rating', 'service_rating', 'location_rating', 'value_rating'
        ]
        
        for rating_field in detailed_ratings:
            rating_value = data.get(rating_field)
            if rating_value is not None and not (1 <= rating_value <= 5):
                raise serializers.ValidationError({
                    rating_field: _('Rating must be between 1 and 5')
                })
        
        return data


class ReviewCreateSerializer(serializers.ModelSerializer):
    """
    Serializer for creating reviews
    """
    class Meta:
        model = Review
        fields = [
            'hotel', 'rating', 'title', 'comment', 'cleanliness_rating',
            'service_rating', 'location_rating', 'value_rating'
        ]
    
    def validate_rating(self, value):
        """Validate rating is between 1 and 5"""
        if not (1 <= value <= 5):
            raise serializers.ValidationError(_('Rating must be between 1 and 5'))
        return value
    
    def validate(self, data):
        """Validate user hasn't already reviewed this hotel"""
        request = self.context.get('request')
        if request and request.user:
            hotel = data.get('hotel')
            if Review.objects.filter(hotel=hotel, user=request.user).exists():
                raise serializers.ValidationError(
                    _('You have already reviewed this hotel')
                )
        
        # Validate detailed ratings
        detailed_ratings = [
            'cleanliness_rating', 'service_rating', 'location_rating', 'value_rating'
        ]
        
        for rating_field in detailed_ratings:
            rating_value = data.get(rating_field)
            if rating_value is not None and not (1 <= rating_value <= 5):
                raise serializers.ValidationError({
                    rating_field: _('Rating must be between 1 and 5')
                })
        
        return data
    
    def create(self, validated_data):
        """Create review with user from request"""
        request = self.context.get('request')
        validated_data['user'] = request.user
        return super().create(validated_data)


class HotelListSerializer(serializers.ModelSerializer):
    """
    Lightweight serializer for hotel lists
    """
    amenities = HotelAmenitySerializer(many=True, read_only=True)
    owner_name = serializers.CharField(source='owner.get_full_name', read_only=True)
    min_price = serializers.SerializerMethodField()
    is_favorited = serializers.SerializerMethodField()
    
    class Meta:
        model = Hotel
        fields = [
            'id', 'name', 'description', 'city', 'country', 'address',
            'rating_avg', 'total_reviews', 'status', 'check_in_time',
            'check_out_time', 'amenities', 'images', 'owner_name',
            'min_price', 'is_favorited', 'created_at'
        ]
        read_only_fields = [
            'id', 'rating_avg', 'total_reviews', 'owner_name', 'created_at'
        ]
    
    def get_min_price(self, obj):
        """Get minimum room price"""
        room_types = obj.room_types.filter(is_available=True)
        if room_types.exists():
            return room_types.order_by('base_price').first().base_price
        return None
    
    def get_is_favorited(self, obj):
        """Check if hotel is favorited by current user"""
        request = self.context.get('request')
        if request and request.user.is_authenticated:
            return Favorite.objects.filter(user=request.user, hotel=obj).exists()
        return False


class HotelDetailSerializer(serializers.ModelSerializer):
    """
    Detailed serializer for hotel details
    """
    amenities = HotelAmenitySerializer(many=True, read_only=True)
    owner_name = serializers.CharField(source='owner.get_full_name', read_only=True)
    room_types = RoomTypeListSerializer(many=True, read_only=True)
    reviews = ReviewSerializer(many=True, read_only=True)
    recent_reviews = serializers.SerializerMethodField()
    is_favorited = serializers.SerializerMethodField()
    distance = serializers.SerializerMethodField()
    
    class Meta:
        model = Hotel
        fields = [
            'id', 'name', 'description', 'owner', 'owner_name', 'address',
            'city', 'country', 'location_lat', 'location_lng', 'rating_avg',
            'total_reviews', 'status', 'check_in_time', 'check_out_time',
            'amenities', 'images', 'policies', 'phone', 'email', 'website',
            'room_types', 'reviews', 'recent_reviews', 'is_favorited',
            'distance', 'created_at', 'updated_at'
        ]
        read_only_fields = [
            'id', 'rating_avg', 'total_reviews', 'owner_name', 'created_at',
            'updated_at'
        ]
    
    def get_recent_reviews(self, obj):
        """Get recent verified reviews"""
        recent_reviews = obj.reviews.filter(is_verified=True).order_by('-created_at')[:5]
        return ReviewSerializer(recent_reviews, many=True).data
    
    def get_is_favorited(self, obj):
        """Check if hotel is favorited by current user"""
        request = self.context.get('request')
        if request and request.user.is_authenticated:
            return Favorite.objects.filter(user=request.user, hotel=obj).exists()
        return False
    
    def get_distance(self, obj):
        """Calculate distance from user location if provided"""
        request = self.context.get('request')
        if not request:
            return None
        
        user_lat = request.query_params.get('user_lat')
        user_lng = request.query_params.get('user_lng')
        
        if user_lat and user_lng and obj.location_lat and obj.location_lng:
            try:
                import math
                user_lat = float(user_lat)
                user_lng = float(user_lng)
                hotel_lat = float(obj.location_lat)
                hotel_lng = float(obj.location_lng)
                
                # Haversine formula
                R = 6371  # Earth's radius in kilometers
                
                lat1, lng1, lat2, lng2 = map(math.radians, [user_lat, user_lng, hotel_lat, hotel_lng])
                dlat = lat2 - lat1
                dlng = lng2 - lng1
                
                a = math.sin(dlat/2)**2 + math.cos(lat1) * math.cos(lat2) * math.sin(dlng/2)**2
                c = 2 * math.asin(math.sqrt(a))
                distance = R * c
                
                return round(distance, 2)
            except (ValueError, TypeError):
                pass
        
        return None


class HotelCreateSerializer(serializers.ModelSerializer):
    """
    Serializer for creating hotels
    """
    class Meta:
        model = Hotel
        fields = [
            'name', 'description', 'address', 'city', 'country',
            'location_lat', 'location_lng', 'check_in_time', 'check_out_time',
            'amenities', 'images', 'policies', 'phone', 'email', 'website'
        ]
    
    def create(self, validated_data):
        """Create hotel with owner from request"""
        request = self.context.get('request')
        validated_data['owner'] = request.user
        return super().create(validated_data)


class HotelUpdateSerializer(serializers.ModelSerializer):
    """
    Serializer for updating hotels
    """
    class Meta:
        model = Hotel
        fields = [
            'name', 'description', 'address', 'city', 'country',
            'location_lat', 'location_lng', 'check_in_time', 'check_out_time',
            'amenities', 'images', 'policies', 'phone', 'email', 'website'
        ]


class FavoriteSerializer(serializers.ModelSerializer):
    """
    Serializer for favorite hotels
    """
    hotel = HotelListSerializer(read_only=True)
    hotel_id = serializers.UUIDField(write_only=True)
    
    class Meta:
        model = Favorite
        fields = ['id', 'hotel', 'hotel_id', 'created_at']
        read_only_fields = ['id', 'created_at']
    
    def validate_hotel_id(self, value):
        """Validate hotel exists and is active"""
        try:
            hotel = Hotel.objects.get(id=value, status=Hotel.Status.ACTIVE)
            return value
        except Hotel.DoesNotExist:
            raise serializers.ValidationError(_('Hotel not found or inactive'))
    
    def validate(self, data):
        """Validate user hasn't already favorited this hotel"""
        request = self.context.get('request')
        if request and request.user:
            hotel_id = data.get('hotel_id')
            if Favorite.objects.filter(user=request.user, hotel_id=hotel_id).exists():
                raise serializers.ValidationError(
                    _('Hotel is already in your favorites')
                )
        return data
    
    def create(self, validated_data):
        """Create favorite with user from request"""
        request = self.context.get('request')
        validated_data['user'] = request.user
        validated_data['hotel_id'] = validated_data.pop('hotel_id')
        return super().create(validated_data)


class HotelSearchSerializer(serializers.Serializer):
    """
    Serializer for hotel search parameters
    """
    search = serializers.CharField(required=False, help_text=_('Search term'))
    city = serializers.CharField(required=False, help_text=_('City name'))
    country = serializers.CharField(required=False, help_text=_('Country name'))
    check_in_date = serializers.DateField(required=False, help_text=_('Check-in date'))
    check_out_date = serializers.DateField(required=False, help_text=_('Check-out date'))
    min_price = serializers.DecimalField(
        max_digits=10, decimal_places=2, required=False,
        help_text=_('Minimum price per night')
    )
    max_price = serializers.DecimalField(
        max_digits=10, decimal_places=2, required=False,
        help_text=_('Maximum price per night')
    )
    min_rating = serializers.DecimalField(
        max_digits=3, decimal_places=2, required=False,
        help_text=_('Minimum rating')
    )
    amenities = serializers.ListField(
        child=serializers.UUIDField(),
        required=False,
        help_text=_('List of amenity IDs')
    )
    latitude = serializers.DecimalField(
        max_digits=10, decimal_places=8, required=False,
        help_text=_('User latitude for distance calculation')
    )
    longitude = serializers.DecimalField(
        max_digits=11, decimal_places=8, required=False,
        help_text=_('User longitude for distance calculation')
    )
    distance_km = serializers.DecimalField(
        max_digits=5, decimal_places=2, required=False,
        help_text=_('Maximum distance in kilometers')
    )
    guests = serializers.IntegerField(
        required=False, min_value=1,
        help_text=_('Number of guests')
    )
    rooms = serializers.IntegerField(
        required=False, min_value=1,
        help_text=_('Number of rooms')
    )
    
    def validate(self, data):
        """Validate search parameters"""
        check_in = data.get('check_in_date')
        check_out = data.get('check_out_date')
        
        if check_in and check_out:
            if check_in >= check_out:
                raise serializers.ValidationError({
                    'check_out_date': _('Check-out date must be after check-in date')
                })
        
        min_price = data.get('min_price')
        max_price = data.get('max_price')
        
        if min_price and max_price and min_price > max_price:
            raise serializers.ValidationError({
                'max_price': _('Maximum price must be greater than minimum price')
            })
        
        # Validate location parameters for distance search
        lat = data.get('latitude')
        lng = data.get('longitude')
        distance = data.get('distance_km')
        
        if any([lat, lng, distance]) and not all([lat, lng, distance]):
            raise serializers.ValidationError(
                _('Latitude, longitude, and distance are all required for location-based search')
            )
        
        return data
