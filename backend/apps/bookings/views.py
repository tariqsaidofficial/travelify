"""
Bookings Views - API views for booking operations
"""
from datetime import datetime, date
from rest_framework import viewsets, status, permissions, generics
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.views import APIView
from django.shortcuts import get_object_or_404
from django.utils.translation import gettext_lazy as _
from django.db.models import Q, Count, Sum, Avg
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import OrderingFilter, SearchFilter
from drf_spectacular.utils import extend_schema, OpenApiResponse

from core.utils import success_response, error_response, paginated_response
from core.permissions import IsOwnerOrReadOnly, IsAdminOrOwner
from .models import Booking, BookingGuest, BookingHistory
from .serializers import (
    BookingListSerializer, BookingDetailSerializer, BookingCreateSerializer,
    BookingUpdateSerializer, BookingCancelSerializer, BookingGuestSerializer,
    BookingHistorySerializer
)
from .services import BookingService, AvailabilityService


class BookingViewSet(viewsets.ModelViewSet):
    """
    ViewSet for booking CRUD operations
    """
    permission_classes = [permissions.IsAuthenticated, IsOwnerOrReadOnly]
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ['status', 'payment_status', 'hotel', 'room_type']
    search_fields = ['booking_number', 'guest_name', 'guest_email', 'hotel__name']
    ordering_fields = ['created_at', 'check_in_date', 'total_amount']
    ordering = ['-created_at']
    
    def get_queryset(self):
        """
        Filter bookings by user unless admin
        """
        user = self.request.user
        if user.is_admin_user():
            return Booking.objects.all().select_related('user', 'hotel', 'room_type')
        return Booking.objects.filter(user=user).select_related('hotel', 'room_type')
    
    def get_serializer_class(self):
        """
        Return appropriate serializer based on action
        """
        if self.action == 'list':
            return BookingListSerializer
        elif self.action == 'create':
            return BookingCreateSerializer
        elif self.action in ['update', 'partial_update']:
            return BookingUpdateSerializer
        return BookingDetailSerializer
    
    @extend_schema(
        summary="List user bookings",
        description="Get list of bookings for authenticated user",
        responses={200: BookingListSerializer(many=True)}
    )
    def list(self, request, *args, **kwargs):
        """List bookings with pagination"""
        queryset = self.filter_queryset(self.get_queryset())
        page = self.paginate_queryset(queryset)
        
        if page is not None:
            serializer = self.get_serializer(page, many=True)
            return self.get_paginated_response(serializer.data)
        
        serializer = self.get_serializer(queryset, many=True)
        return success_response(data=serializer.data)
    
    @extend_schema(
        summary="Create new booking",
        description="Create a new hotel booking",
        request=BookingCreateSerializer,
        responses={
            201: BookingDetailSerializer,
            400: OpenApiResponse(description="Validation errors")
        }
    )
    def create(self, request, *args, **kwargs):
        """Create new booking"""
        serializer = self.get_serializer(data=request.data)
        
        if serializer.is_valid():
            try:
                booking = serializer.save()
                detail_serializer = BookingDetailSerializer(booking)
                
                return Response(
                    success_response(
                        data=detail_serializer.data,
                        message=_('Booking created successfully')
                    ),
                    status=status.HTTP_201_CREATED
                )
            except Exception as e:
                return Response(
                    error_response(message=str(e)),
                    status=status.HTTP_400_BAD_REQUEST
                )
        
        return Response(
            error_response(
                message=_('Booking creation failed'),
                errors=serializer.errors
            ),
            status=status.HTTP_400_BAD_REQUEST
        )
    
    @extend_schema(
        summary="Get booking details",
        description="Get detailed information about a specific booking",
        responses={200: BookingDetailSerializer}
    )
    def retrieve(self, request, *args, **kwargs):
        """Get booking details"""
        booking = self.get_object()
        serializer = self.get_serializer(booking)
        return success_response(data=serializer.data)
    
    @extend_schema(
        summary="Update booking",
        description="Update booking information",
        request=BookingUpdateSerializer,
        responses={200: BookingDetailSerializer}
    )
    def update(self, request, *args, **kwargs):
        """Update booking"""
        partial = kwargs.pop('partial', False)
        booking = self.get_object()
        serializer = self.get_serializer(booking, data=request.data, partial=partial)
        
        if serializer.is_valid():
            serializer.save()
            detail_serializer = BookingDetailSerializer(booking)
            
            return success_response(
                data=detail_serializer.data,
                message=_('Booking updated successfully')
            )
        
        return Response(
            error_response(
                message=_('Booking update failed'),
                errors=serializer.errors
            ),
            status=status.HTTP_400_BAD_REQUEST
        )
    
    @action(detail=True, methods=['get'])
    def guests(self, request, pk=None):
        """Get booking guests"""
        booking = self.get_object()
        guests = booking.guests.all()
        serializer = BookingGuestSerializer(guests, many=True)
        return success_response(data=serializer.data)
    
    @action(detail=True, methods=['get'])
    def history(self, request, pk=None):
        """Get booking history"""
        booking = self.get_object()
        history = booking.history.all().order_by('-created_at')
        serializer = BookingHistorySerializer(history, many=True)
        return success_response(data=serializer.data)


class CancelBookingView(APIView):
    """
    View for cancelling bookings
    """
    permission_classes = [permissions.IsAuthenticated]
    
    @extend_schema(
        summary="Cancel booking",
        description="Cancel a booking and process refund if applicable",
        request=BookingCancelSerializer,
        responses={
            200: OpenApiResponse(description="Booking cancelled successfully"),
            400: OpenApiResponse(description="Cannot cancel booking")
        }
    )
    def post(self, request, booking_id):
        """Cancel booking"""
        booking = get_object_or_404(Booking, id=booking_id)
        
        # Check permissions
        if booking.user != request.user and not request.user.is_admin_user():
            return Response(
                error_response(message=_('Permission denied')),
                status=status.HTTP_403_FORBIDDEN
            )
        
        serializer = BookingCancelSerializer(
            data=request.data,
            context={'booking': booking}
        )
        
        if serializer.is_valid():
            try:
                reason = serializer.validated_data.get('reason', '')
                success = BookingService.cancel_booking(
                    booking, reason, cancelled_by=request.user
                )
                
                if success:
                    return success_response(
                        message=_('Booking cancelled successfully')
                    )
                else:
                    return Response(
                        error_response(message=_('Failed to cancel booking')),
                        status=status.HTTP_400_BAD_REQUEST
                    )
                    
            except Exception as e:
                return Response(
                    error_response(message=str(e)),
                    status=status.HTTP_400_BAD_REQUEST
                )
        
        return Response(
            error_response(
                message=_('Invalid cancellation request'),
                errors=serializer.errors
            ),
            status=status.HTTP_400_BAD_REQUEST
        )


class ConfirmBookingView(APIView):
    """
    View for confirming bookings (admin only)
    """
    permission_classes = [permissions.IsAuthenticated]
    
    @extend_schema(
        summary="Confirm booking",
        description="Confirm a pending booking (admin only)",
        responses={
            200: OpenApiResponse(description="Booking confirmed successfully"),
            403: OpenApiResponse(description="Permission denied")
        }
    )
    def post(self, request, booking_id):
        """Confirm booking"""
        if not request.user.is_admin_user():
            return Response(
                error_response(message=_('Permission denied')),
                status=status.HTTP_403_FORBIDDEN
            )
        
        booking = get_object_or_404(Booking, id=booking_id)
        
        try:
            success = BookingService.confirm_booking(
                booking, confirmed_by=request.user
            )
            
            if success:
                return success_response(
                    message=_('Booking confirmed successfully')
                )
            else:
                return Response(
                    error_response(message=_('Failed to confirm booking')),
                    status=status.HTTP_400_BAD_REQUEST
                )
                
        except Exception as e:
            return Response(
                error_response(message=str(e)),
                status=status.HTTP_400_BAD_REQUEST
            )


class CheckAvailabilityView(APIView):
    """
    View for checking room availability
    """
    permission_classes = [permissions.IsAuthenticated]
    
    @extend_schema(
        summary="Check availability",
        description="Check room availability for given dates",
        responses={200: OpenApiResponse(description="Availability information")}
    )
    def post(self, request):
        """Check room availability"""
        try:
            hotel_id = request.data.get('hotel_id')
            room_type_id = request.data.get('room_type_id')
            check_in_date = datetime.strptime(
                request.data.get('check_in_date'), '%Y-%m-%d'
            ).date()
            check_out_date = datetime.strptime(
                request.data.get('check_out_date'), '%Y-%m-%d'
            ).date()
            num_rooms = request.data.get('num_rooms', 1)
            
            # Get hotel and room type
            from apps.hotels.models import Hotel, RoomType
            hotel = get_object_or_404(Hotel, id=hotel_id)
            room_type = get_object_or_404(RoomType, id=room_type_id)
            
            # Check availability
            availability = BookingService.check_availability(
                hotel, room_type, check_in_date, check_out_date, num_rooms
            )
            
            return success_response(data=availability)
            
        except Exception as e:
            return Response(
                error_response(message=str(e)),
                status=status.HTTP_400_BAD_REQUEST
            )


class CalculatePricingView(APIView):
    """
    View for calculating booking pricing
    """
    permission_classes = [permissions.IsAuthenticated]
    
    @extend_schema(
        summary="Calculate pricing",
        description="Calculate total booking price with taxes and discounts",
        responses={200: OpenApiResponse(description="Pricing information")}
    )
    def post(self, request):
        """Calculate booking pricing"""
        try:
            room_type_id = request.data.get('room_type_id')
            check_in_date = datetime.strptime(
                request.data.get('check_in_date'), '%Y-%m-%d'
            ).date()
            check_out_date = datetime.strptime(
                request.data.get('check_out_date'), '%Y-%m-%d'
            ).date()
            num_rooms = request.data.get('num_rooms', 1)
            loyalty_points_used = request.data.get('loyalty_points_used', 0)
            
            # Get room type
            from apps.hotels.models import RoomType
            room_type = get_object_or_404(RoomType, id=room_type_id)
            
            # Calculate pricing
            pricing = BookingService.calculate_total_price(
                room_type, check_in_date, check_out_date, 
                num_rooms, loyalty_points_used
            )
            
            if pricing:
                return success_response(data=pricing)
            else:
                return Response(
                    error_response(message=_('Error calculating pricing')),
                    status=status.HTTP_400_BAD_REQUEST
                )
            
        except Exception as e:
            return Response(
                error_response(message=str(e)),
                status=status.HTTP_400_BAD_REQUEST
            )


class BookingHistoryView(generics.ListAPIView):
    """
    View for booking history
    """
    serializer_class = BookingHistorySerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [DjangoFilterBackend, OrderingFilter]
    filterset_fields = ['previous_status', 'new_status', 'changed_by']
    ordering = ['-created_at']
    
    def get_queryset(self):
        """Get booking history for user's bookings"""
        user = self.request.user
        if user.is_admin_user():
            return BookingHistory.objects.all().select_related(
                'booking', 'changed_by'
            )
        
        return BookingHistory.objects.filter(
            booking__user=user
        ).select_related('booking', 'changed_by')
    
    @extend_schema(
        summary="Get booking history",
        description="Get history of booking status changes",
        responses={200: BookingHistorySerializer(many=True)}
    )
    def get(self, request, *args, **kwargs):
        """Get booking history"""
        return super().get(request, *args, **kwargs)


class BookingStatisticsView(APIView):
    """
    View for booking statistics
    """
    permission_classes = [permissions.IsAuthenticated]
    
    @extend_schema(
        summary="Get booking statistics",
        description="Get booking statistics for the user",
        responses={200: OpenApiResponse(description="Booking statistics")}
    )
    def get(self, request):
        """Get booking statistics"""
        user = request.user
        
        # Get user's bookings
        bookings = Booking.objects.filter(user=user)
        
        # Calculate statistics
        total_bookings = bookings.count()
        confirmed_bookings = bookings.filter(status=Booking.Status.CONFIRMED).count()
        completed_bookings = bookings.filter(status=Booking.Status.COMPLETED).count()
        cancelled_bookings = bookings.filter(status=Booking.Status.CANCELLED).count()
        
        # Calculate totals
        total_spent = bookings.filter(
            status__in=[Booking.Status.CONFIRMED, Booking.Status.COMPLETED]
        ).aggregate(total=Sum('total_amount'))['total'] or 0
        
        # Calculate average booking value
        avg_booking_value = bookings.filter(
            status__in=[Booking.Status.CONFIRMED, Booking.Status.COMPLETED]
        ).aggregate(avg=Avg('total_amount'))['avg'] or 0
        
        # Get upcoming bookings
        upcoming_bookings = bookings.filter(
            status__in=[Booking.Status.PENDING, Booking.Status.CONFIRMED],
            check_in_date__gte=date.today()
        ).count()
        
        # Get loyalty points earned from bookings
        loyalty_points_earned = bookings.aggregate(
            total=Sum('loyalty_points_earned')
        )['total'] or 0
        
        statistics = {
            'total_bookings': total_bookings,
            'confirmed_bookings': confirmed_bookings,
            'completed_bookings': completed_bookings,
            'cancelled_bookings': cancelled_bookings,
            'upcoming_bookings': upcoming_bookings,
            'total_spent': float(total_spent),
            'average_booking_value': float(avg_booking_value),
            'loyalty_points_earned': loyalty_points_earned,
            'cancellation_rate': (cancelled_bookings / total_bookings * 100) if total_bookings > 0 else 0
        }
        
        return success_response(data=statistics)
