"""
Hotels Filters - Django filters for hotel search and filtering
"""
import django_filters
from django.db.models import Q, Min, Max
from django.utils.translation import gettext_lazy as _
from .models import Hotel, RoomType, HotelAmenity, Review


class HotelFilter(django_filters.FilterSet):
    """
    Filter set for Hotel model with advanced search capabilities
    """
    
    # Location filters
    city = django_filters.CharFilter(
        field_name='city',
        lookup_expr='icontains',
        label=_('City')
    )
    
    country = django_filters.CharFilter(
        field_name='country',
        lookup_expr='icontains',
        label=_('Country')
    )
    
    # Search filter
    search = django_filters.CharFilter(
        method='filter_search',
        label=_('Search')
    )
    
    # Rating filter
    min_rating = django_filters.NumberFilter(
        field_name='rating_avg',
        lookup_expr='gte',
        label=_('Minimum Rating')
    )
    
    rating_range = django_filters.RangeFilter(
        field_name='rating_avg',
        label=_('Rating Range')
    )
    
    # Price filters (based on room types)
    min_price = django_filters.NumberFilter(
        method='filter_min_price',
        label=_('Minimum Price')
    )
    
    max_price = django_filters.NumberFilter(
        method='filter_max_price',
        label=_('Maximum Price')
    )
    
    price_range = django_filters.RangeFilter(
        method='filter_price_range',
        label=_('Price Range')
    )
    
    # Amenities filter
    amenities = django_filters.ModelMultipleChoiceFilter(
        queryset=HotelAmenity.objects.filter(is_active=True),
        field_name='amenities',
        label=_('Amenities')
    )
    
    # Status filter
    status = django_filters.ChoiceFilter(
        choices=Hotel.Status.choices,
        label=_('Status')
    )
    
    # Date availability filters
    check_in_date = django_filters.DateFilter(
        method='filter_availability',
        label=_('Check-in Date')
    )
    
    check_out_date = django_filters.DateFilter(
        method='filter_availability',
        label=_('Check-out Date')
    )
    
    # Location-based distance filter
    latitude = django_filters.NumberFilter(
        method='filter_distance',
        label=_('Latitude')
    )
    
    longitude = django_filters.NumberFilter(
        method='filter_distance',
        label=_('Longitude')
    )
    
    distance_km = django_filters.NumberFilter(
        method='filter_distance',
        label=_('Distance (km)')
    )
    
    # Ordering
    ordering = django_filters.OrderingFilter(
        fields=(
            ('rating_avg', 'rating'),
            ('created_at', 'created'),
            ('name', 'name'),
        ),
        field_labels={
            'rating_avg': _('Rating'),
            'created_at': _('Date Created'),
            'name': _('Name'),
        }
    )
    
    class Meta:
        model = Hotel
        fields = [
            'city', 'country', 'status', 'amenities'
        ]
    
    def filter_search(self, queryset, name, value):
        """
        Search across multiple fields
        """
        if not value:
            return queryset
        
        return queryset.filter(
            Q(name__icontains=value) |
            Q(description__icontains=value) |
            Q(address__icontains=value) |
            Q(city__icontains=value) |
            Q(country__icontains=value)
        )
    
    def filter_min_price(self, queryset, name, value):
        """
        Filter hotels by minimum room price
        """
        if not value:
            return queryset
        
        return queryset.filter(
            room_types__base_price__gte=value
        ).distinct()
    
    def filter_max_price(self, queryset, name, value):
        """
        Filter hotels by maximum room price
        """
        if not value:
            return queryset
        
        return queryset.filter(
            room_types__base_price__lte=value
        ).distinct()
    
    def filter_price_range(self, queryset, name, value):
        """
        Filter hotels by price range
        """
        if not value or not (value.start and value.stop):
            return queryset
        
        return queryset.filter(
            room_types__base_price__range=(value.start, value.stop)
        ).distinct()
    
    def filter_availability(self, queryset, name, value):
        """
        Filter hotels by room availability for specific dates
        """
        if not value:
            return queryset
        
        # This is a simplified version - in practice, you'd need both check-in and check-out dates
        # and would check against the Availability model
        check_in = self.request.GET.get('check_in_date')
        check_out = self.request.GET.get('check_out_date')
        
        if check_in and check_out:
            return queryset.filter(
                room_types__availabilities__date__range=[check_in, check_out],
                room_types__availabilities__available_rooms__gt=0,
                room_types__availabilities__is_blocked=False
            ).distinct()
        
        return queryset
    
    def filter_distance(self, queryset, name, value):
        """
        Filter hotels by distance from a point (requires all three: lat, lng, distance)
        """
        request = self.request
        lat = request.GET.get('latitude')
        lng = request.GET.get('longitude')
        distance = request.GET.get('distance_km')
        
        if not all([lat, lng, distance]):
            return queryset
        
        try:
            lat = float(lat)
            lng = float(lng)
            distance = float(distance)
            
            # Using Haversine formula approximation
            # Note: For production, consider using PostGIS for more accurate calculations
            return queryset.extra(
                where=[
                    """
                    (6371 * acos(
                        cos(radians(%s)) * cos(radians(location_lat)) * 
                        cos(radians(location_lng) - radians(%s)) + 
                        sin(radians(%s)) * sin(radians(location_lat))
                    )) <= %s
                    """
                ],
                params=[lat, lng, lat, distance]
            ).filter(
                location_lat__isnull=False,
                location_lng__isnull=False
            )
        except (ValueError, TypeError):
            return queryset


class RoomTypeFilter(django_filters.FilterSet):
    """
    Filter set for RoomType model
    """
    
    # Hotel filter
    hotel = django_filters.ModelChoiceFilter(
        queryset=Hotel.objects.filter(status=Hotel.Status.ACTIVE),
        label=_('Hotel')
    )
    
    # Capacity filter
    min_capacity = django_filters.NumberFilter(
        field_name='capacity',
        lookup_expr='gte',
        label=_('Minimum Capacity')
    )
    
    max_capacity = django_filters.NumberFilter(
        field_name='capacity',
        lookup_expr='lte',
        label=_('Maximum Capacity')
    )
    
    capacity_range = django_filters.RangeFilter(
        field_name='capacity',
        label=_('Capacity Range')
    )
    
    # Price filters
    min_price = django_filters.NumberFilter(
        field_name='base_price',
        lookup_expr='gte',
        label=_('Minimum Price')
    )
    
    max_price = django_filters.NumberFilter(
        field_name='base_price',
        lookup_expr='lte',
        label=_('Maximum Price')
    )
    
    price_range = django_filters.RangeFilter(
        field_name='base_price',
        label=_('Price Range')
    )
    
    # Bed type filter
    bed_type = django_filters.CharFilter(
        field_name='bed_type',
        lookup_expr='icontains',
        label=_('Bed Type')
    )
    
    # Size filter
    min_size = django_filters.NumberFilter(
        field_name='size_sqm',
        lookup_expr='gte',
        label=_('Minimum Size (sqm)')
    )
    
    # Availability filter
    is_available = django_filters.BooleanFilter(
        field_name='is_available',
        label=_('Available')
    )
    
    # Ordering
    ordering = django_filters.OrderingFilter(
        fields=(
            ('base_price', 'price'),
            ('capacity', 'capacity'),
            ('size_sqm', 'size'),
            ('created_at', 'created'),
        ),
        field_labels={
            'base_price': _('Price'),
            'capacity': _('Capacity'),
            'size_sqm': _('Size'),
            'created_at': _('Date Created'),
        }
    )
    
    class Meta:
        model = RoomType
        fields = [
            'hotel', 'bed_type', 'is_available'
        ]


class ReviewFilter(django_filters.FilterSet):
    """
    Filter set for Review model
    """
    
    # Hotel filter
    hotel = django_filters.ModelChoiceFilter(
        queryset=Hotel.objects.filter(status=Hotel.Status.ACTIVE),
        label=_('Hotel')
    )
    
    # Rating filter
    min_rating = django_filters.NumberFilter(
        field_name='rating',
        lookup_expr='gte',
        label=_('Minimum Rating')
    )
    
    rating = django_filters.ChoiceFilter(
        choices=[(i, f'{i} Star{"s" if i != 1 else ""}') for i in range(1, 6)],
        label=_('Rating')
    )
    
    # Verification filter
    is_verified = django_filters.BooleanFilter(
        field_name='is_verified',
        label=_('Verified Reviews Only')
    )
    
    # Featured filter
    is_featured = django_filters.BooleanFilter(
        field_name='is_featured',
        label=_('Featured Reviews Only')
    )
    
    # Date filter
    date_range = django_filters.DateFromToRangeFilter(
        field_name='created_at',
        label=_('Date Range')
    )
    
    # Search filter
    search = django_filters.CharFilter(
        method='filter_search',
        label=_('Search')
    )
    
    # Ordering
    ordering = django_filters.OrderingFilter(
        fields=(
            ('rating', 'rating'),
            ('created_at', 'created'),
        ),
        field_labels={
            'rating': _('Rating'),
            'created_at': _('Date Created'),
        }
    )
    
    class Meta:
        model = Review
        fields = [
            'hotel', 'rating', 'is_verified', 'is_featured'
        ]
    
    def filter_search(self, queryset, name, value):
        """
        Search across review content
        """
        if not value:
            return queryset
        
        return queryset.filter(
            Q(title__icontains=value) |
            Q(comment__icontains=value) |
            Q(hotel_response__icontains=value)
        )
