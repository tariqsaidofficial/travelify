"""
Hotels Views - API views for hotel operations
"""
from datetime import datetime, date
from rest_framework import viewsets, status, permissions, generics
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.views import APIView
from django.shortcuts import get_object_or_404
from django.utils.translation import gettext_lazy as _
from django.db.models import Q, Avg, Count, Min, Max
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import OrderingFilter, SearchFilter
from drf_spectacular.utils import extend_schema, OpenApiResponse

from core.utils import success_response, error_response, paginated_response
from core.permissions import IsOwnerOrReadOnly, IsAdminOrOwner
from apps.accounts.permissions import IsHotelOwner, IsVerified
from .models import HotelAmenity, Hotel, RoomType, Availability, Review, Favorite
from .serializers import (
    HotelAmenitySerializer, HotelListSerializer, HotelDetailSerializer,
    HotelCreateSerializer, HotelUpdateSerializer, RoomTypeListSerializer,
    RoomTypeDetailSerializer, AvailabilitySerializer, ReviewSerializer,
    ReviewCreateSerializer, FavoriteSerializer, HotelSearchSerializer
)
from .filters import HotelFilter, RoomTypeFilter, ReviewFilter


class HotelAmenityViewSet(viewsets.ReadOnlyModelViewSet):
    """
    ViewSet for hotel amenities (read-only)
    """
    queryset = HotelAmenity.objects.filter(is_active=True)
    serializer_class = HotelAmenitySerializer
    permission_classes = [permissions.AllowAny]
    
    @extend_schema(
        summary="List hotel amenities",
        description="Get list of available hotel amenities",
        responses={200: HotelAmenitySerializer(many=True)}
    )
    def list(self, request, *args, **kwargs):
        """List amenities"""
        return super().list(request, *args, **kwargs)


class HotelViewSet(viewsets.ModelViewSet):
    """
    ViewSet for hotel CRUD operations
    """
    permission_classes = [permissions.IsAuthenticatedOrReadOnly, IsOwnerOrReadOnly]
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_class = HotelFilter
    search_fields = ['name', 'description', 'city', 'country', 'address']
    ordering_fields = ['rating_avg', 'created_at', 'name']
    ordering = ['-rating_avg']
    
    def get_queryset(self):
        """
        Filter hotels based on user permissions
        """
        user = self.request.user
        if user.is_authenticated and user.is_admin_user():
            return Hotel.objects.all().select_related('owner').prefetch_related('amenities')
        elif user.is_authenticated and user.role == 'HOTEL_OWNER':
            # Hotel owners can see their own hotels and active hotels
            return Hotel.objects.filter(
                Q(owner=user) | Q(status=Hotel.Status.ACTIVE)
            ).select_related('owner').prefetch_related('amenities')
        else:
            # Regular users and anonymous users see only active hotels
            return Hotel.objects.filter(
                status=Hotel.Status.ACTIVE
            ).select_related('owner').prefetch_related('amenities')
    
    def get_serializer_class(self):
        """
        Return appropriate serializer based on action
        """
        if self.action == 'list':
            return HotelListSerializer
        elif self.action == 'create':
            return HotelCreateSerializer
        elif self.action in ['update', 'partial_update']:
            return HotelUpdateSerializer
        return HotelDetailSerializer
    
    def get_permissions(self):
        """
        Set permissions based on action
        """
        if self.action == 'create':
            permission_classes = [permissions.IsAuthenticated, IsHotelOwner]
        elif self.action in ['update', 'partial_update', 'destroy']:
            permission_classes = [permissions.IsAuthenticated, IsOwnerOrReadOnly]
        else:
            permission_classes = [permissions.AllowAny]
        
        return [permission() for permission in permission_classes]
    
    @extend_schema(
        summary="List hotels",
        description="Get list of hotels with filtering and search",
        responses={200: HotelListSerializer(many=True)}
    )
    def list(self, request, *args, **kwargs):
        """List hotels with pagination"""
        queryset = self.filter_queryset(self.get_queryset())
        page = self.paginate_queryset(queryset)
        
        if page is not None:
            serializer = self.get_serializer(page, many=True)
            return self.get_paginated_response(serializer.data)
        
        serializer = self.get_serializer(queryset, many=True)
        return success_response(data=serializer.data)
    
    @extend_schema(
        summary="Create hotel",
        description="Create a new hotel (hotel owners only)",
        request=HotelCreateSerializer,
        responses={
            201: HotelDetailSerializer,
            400: OpenApiResponse(description="Validation errors")
        }
    )
    def create(self, request, *args, **kwargs):
        """Create new hotel"""
        serializer = self.get_serializer(data=request.data)
        
        if serializer.is_valid():
            hotel = serializer.save()
            detail_serializer = HotelDetailSerializer(hotel, context={'request': request})
            
            return Response(
                success_response(
                    data=detail_serializer.data,
                    message=_('Hotel created successfully')
                ),
                status=status.HTTP_201_CREATED
            )
        
        return Response(
            error_response(
                message=_('Hotel creation failed'),
                errors=serializer.errors
            ),
            status=status.HTTP_400_BAD_REQUEST
        )
    
    @extend_schema(
        summary="Get hotel details",
        description="Get detailed information about a specific hotel",
        responses={200: HotelDetailSerializer}
    )
    def retrieve(self, request, *args, **kwargs):
        """Get hotel details"""
        hotel = self.get_object()
        serializer = self.get_serializer(hotel)
        return success_response(data=serializer.data)
    
    @action(detail=True, methods=['get'])
    def rooms(self, request, pk=None):
        """Get hotel room types"""
        hotel = self.get_object()
        room_types = hotel.room_types.filter(is_available=True)
        serializer = RoomTypeListSerializer(room_types, many=True)
        return success_response(data=serializer.data)
    
    @action(detail=True, methods=['get'])
    def reviews(self, request, pk=None):
        """Get hotel reviews"""
        hotel = self.get_object()
        reviews = hotel.reviews.filter(is_verified=True).order_by('-created_at')
        
        # Apply pagination
        page = self.paginate_queryset(reviews)
        if page is not None:
            serializer = ReviewSerializer(page, many=True)
            return self.get_paginated_response(serializer.data)
        
        serializer = ReviewSerializer(reviews, many=True)
        return success_response(data=serializer.data)


class RoomTypeViewSet(viewsets.ModelViewSet):
    """
    ViewSet for room type operations
    """
    permission_classes = [permissions.IsAuthenticatedOrReadOnly, IsOwnerOrReadOnly]
    filter_backends = [DjangoFilterBackend, OrderingFilter]
    filterset_class = RoomTypeFilter
    ordering_fields = ['base_price', 'capacity', 'created_at']
    ordering = ['base_price']
    
    def get_queryset(self):
        """
        Filter room types based on user permissions
        """
        user = self.request.user
        if user.is_authenticated and user.is_admin_user():
            return RoomType.objects.all().select_related('hotel')
        elif user.is_authenticated and user.role == 'HOTEL_OWNER':
            return RoomType.objects.filter(
                Q(hotel__owner=user) | Q(hotel__status=Hotel.Status.ACTIVE, is_available=True)
            ).select_related('hotel')
        else:
            return RoomType.objects.filter(
                hotel__status=Hotel.Status.ACTIVE, is_available=True
            ).select_related('hotel')
    
    def get_serializer_class(self):
        """
        Return appropriate serializer based on action
        """
        if self.action in ['list']:
            return RoomTypeListSerializer
        return RoomTypeDetailSerializer


class ReviewViewSet(viewsets.ModelViewSet):
    """
    ViewSet for review operations
    """
    permission_classes = [permissions.IsAuthenticatedOrReadOnly, IsOwnerOrReadOnly]
    filter_backends = [DjangoFilterBackend, OrderingFilter]
    filterset_class = ReviewFilter
    ordering_fields = ['rating', 'created_at']
    ordering = ['-created_at']
    
    def get_queryset(self):
        """
        Filter reviews based on user permissions
        """
        user = self.request.user
        if user.is_authenticated and user.is_admin_user():
            return Review.objects.all().select_related('hotel', 'user')
        else:
            return Review.objects.filter(
                is_verified=True
            ).select_related('hotel', 'user')
    
    def get_serializer_class(self):
        """
        Return appropriate serializer based on action
        """
        if self.action == 'create':
            return ReviewCreateSerializer
        return ReviewSerializer
    
    def get_permissions(self):
        """
        Set permissions based on action
        """
        if self.action == 'create':
            permission_classes = [permissions.IsAuthenticated, IsVerified]
        elif self.action in ['update', 'partial_update', 'destroy']:
            permission_classes = [permissions.IsAuthenticated, IsOwnerOrReadOnly]
        else:
            permission_classes = [permissions.AllowAny]
        
        return [permission() for permission in permission_classes]


class FavoriteViewSet(viewsets.ModelViewSet):
    """
    ViewSet for favorite hotel operations
    """
    serializer_class = FavoriteSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_queryset(self):
        """
        Return user's favorite hotels
        """
        return Favorite.objects.filter(user=self.request.user).select_related('hotel')
    
    def perform_create(self, serializer):
        """
        Create favorite with current user
        """
        serializer.save(user=self.request.user)


class HotelSearchView(APIView):
    """
    Advanced hotel search with multiple filters
    """
    permission_classes = [permissions.AllowAny]
    
    @extend_schema(
        summary="Search hotels",
        description="Advanced hotel search with multiple filters",
        request=HotelSearchSerializer,
        responses={200: HotelListSerializer(many=True)}
    )
    def post(self, request):
        """Search hotels"""
        serializer = HotelSearchSerializer(data=request.data)
        
        if serializer.is_valid():
            # Start with active hotels
            queryset = Hotel.objects.filter(status=Hotel.Status.ACTIVE)
            
            # Apply filters
            search_data = serializer.validated_data
            
            # Text search
            if search_data.get('search'):
                search_term = search_data['search']
                queryset = queryset.filter(
                    Q(name__icontains=search_term) |
                    Q(description__icontains=search_term) |
                    Q(city__icontains=search_term) |
                    Q(country__icontains=search_term)
                )
            
            # Location filters
            if search_data.get('city'):
                queryset = queryset.filter(city__icontains=search_data['city'])
            
            if search_data.get('country'):
                queryset = queryset.filter(country__icontains=search_data['country'])
            
            # Rating filter
            if search_data.get('min_rating'):
                queryset = queryset.filter(rating_avg__gte=search_data['min_rating'])
            
            # Price filters (based on room types)
            if search_data.get('min_price'):
                queryset = queryset.filter(
                    room_types__base_price__gte=search_data['min_price']
                ).distinct()
            
            if search_data.get('max_price'):
                queryset = queryset.filter(
                    room_types__base_price__lte=search_data['max_price']
                ).distinct()
            
            # Amenities filter
            if search_data.get('amenities'):
                queryset = queryset.filter(
                    amenities__in=search_data['amenities']
                ).distinct()
            
            # Capacity filter
            if search_data.get('guests'):
                queryset = queryset.filter(
                    room_types__capacity__gte=search_data['guests']
                ).distinct()
            
            # Distance filter
            if all([search_data.get('latitude'), search_data.get('longitude'), search_data.get('distance_km')]):
                lat = search_data['latitude']
                lng = search_data['longitude']
                distance = search_data['distance_km']
                
                queryset = queryset.extra(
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
            
            # Order by rating by default
            queryset = queryset.order_by('-rating_avg')
            
            # Serialize results
            serializer = HotelListSerializer(
                queryset, many=True, context={'request': request}
            )
            
            return success_response(data=serializer.data)
        
        return Response(
            error_response(
                message=_('Invalid search parameters'),
                errors=serializer.errors
            ),
            status=status.HTTP_400_BAD_REQUEST
        )


class HotelRoomTypesView(generics.ListAPIView):
    """
    View for listing hotel room types
    """
    serializer_class = RoomTypeListSerializer
    permission_classes = [permissions.AllowAny]
    
    def get_queryset(self):
        """Get room types for specific hotel"""
        hotel_id = self.kwargs['hotel_id']
        return RoomType.objects.filter(
            hotel_id=hotel_id,
            hotel__status=Hotel.Status.ACTIVE,
            is_available=True
        )


class HotelAvailabilityView(APIView):
    """
    View for checking hotel availability
    """
    permission_classes = [permissions.AllowAny]
    
    def get(self, request, hotel_id):
        """Check hotel availability"""
        hotel = get_object_or_404(Hotel, id=hotel_id, status=Hotel.Status.ACTIVE)
        
        check_in = request.query_params.get('check_in')
        check_out = request.query_params.get('check_out')
        
        if not check_in or not check_out:
            return Response(
                error_response(message=_('Check-in and check-out dates are required')),
                status=status.HTTP_400_BAD_REQUEST
            )
        
        try:
            check_in_date = datetime.strptime(check_in, '%Y-%m-%d').date()
            check_out_date = datetime.strptime(check_out, '%Y-%m-%d').date()
            
            # Get available room types
            available_rooms = hotel.get_available_rooms(check_in_date, check_out_date)
            serializer = RoomTypeListSerializer(available_rooms, many=True)
            
            return success_response(data=serializer.data)
            
        except ValueError:
            return Response(
                error_response(message=_('Invalid date format. Use YYYY-MM-DD')),
                status=status.HTTP_400_BAD_REQUEST
            )


class HotelReviewsView(generics.ListCreateAPIView):
    """
    View for listing and creating hotel reviews
    """
    serializer_class = ReviewSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]
    
    def get_queryset(self):
        """Get reviews for specific hotel"""
        hotel_id = self.kwargs['hotel_id']
        return Review.objects.filter(
            hotel_id=hotel_id,
            is_verified=True
        ).order_by('-created_at')
    
    def get_serializer_class(self):
        """Return appropriate serializer"""
        if self.request.method == 'POST':
            return ReviewCreateSerializer
        return ReviewSerializer
    
    def perform_create(self, serializer):
        """Create review with hotel and user"""
        hotel_id = self.kwargs['hotel_id']
        hotel = get_object_or_404(Hotel, id=hotel_id)
        serializer.save(hotel=hotel, user=self.request.user)


class ToggleFavoriteView(APIView):
    """
    View for toggling hotel favorite status
    """
    permission_classes = [permissions.IsAuthenticated]
    
    def post(self, request, hotel_id):
        """Toggle favorite status"""
        hotel = get_object_or_404(Hotel, id=hotel_id, status=Hotel.Status.ACTIVE)
        
        favorite, created = Favorite.objects.get_or_create(
            user=request.user,
            hotel=hotel
        )
        
        if not created:
            favorite.delete()
            return success_response(
                data={'is_favorited': False},
                message=_('Hotel removed from favorites')
            )
        else:
            return success_response(
                data={'is_favorited': True},
                message=_('Hotel added to favorites')
            )


class NearbyHotelsView(APIView):
    """
    View for finding nearby hotels
    """
    permission_classes = [permissions.AllowAny]
    
    def get(self, request):
        """Get nearby hotels"""
        lat = request.query_params.get('latitude')
        lng = request.query_params.get('longitude')
        distance = request.query_params.get('distance', 10)  # Default 10km
        
        if not lat or not lng:
            return Response(
                error_response(message=_('Latitude and longitude are required')),
                status=status.HTTP_400_BAD_REQUEST
            )
        
        try:
            lat = float(lat)
            lng = float(lng)
            distance = float(distance)
            
            # Find nearby hotels using Haversine formula
            queryset = Hotel.objects.filter(
                status=Hotel.Status.ACTIVE,
                location_lat__isnull=False,
                location_lng__isnull=False
            ).extra(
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
            ).order_by('-rating_avg')
            
            serializer = HotelListSerializer(
                queryset, many=True, context={'request': request}
            )
            
            return success_response(data=serializer.data)
            
        except ValueError:
            return Response(
                error_response(message=_('Invalid coordinates or distance')),
                status=status.HTTP_400_BAD_REQUEST
            )


class FeaturedHotelsView(generics.ListAPIView):
    """
    View for featured hotels (highest rated)
    """
    serializer_class = HotelListSerializer
    permission_classes = [permissions.AllowAny]
    
    def get_queryset(self):
        """Get featured hotels"""
        return Hotel.objects.filter(
            status=Hotel.Status.ACTIVE,
            rating_avg__gte=4.0
        ).order_by('-rating_avg', '-total_reviews')[:10]


class RoomTypeAvailabilityView(APIView):
    """
    View for checking room type availability
    """
    permission_classes = [permissions.AllowAny]
    
    def get(self, request, room_type_id):
        """Get room type availability"""
        room_type = get_object_or_404(RoomType, id=room_type_id, is_available=True)
        
        start_date = request.query_params.get('start_date')
        end_date = request.query_params.get('end_date')
        
        if start_date and end_date:
            try:
                start = datetime.strptime(start_date, '%Y-%m-%d').date()
                end = datetime.strptime(end_date, '%Y-%m-%d').date()
                
                availabilities = room_type.availabilities.filter(
                    date__range=[start, end]
                ).order_by('date')
                
                serializer = AvailabilitySerializer(availabilities, many=True)
                return success_response(data=serializer.data)
                
            except ValueError:
                return Response(
                    error_response(message=_('Invalid date format. Use YYYY-MM-DD')),
                    status=status.HTTP_400_BAD_REQUEST
                )
        
        # Return all future availability
        availabilities = room_type.availabilities.filter(
            date__gte=date.today()
        ).order_by('date')[:30]  # Limit to 30 days
        
        serializer = AvailabilitySerializer(availabilities, many=True)
        return success_response(data=serializer.data)
