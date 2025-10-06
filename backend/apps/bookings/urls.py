"""
Bookings URLs - URL patterns for booking endpoints
"""
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

# Create router for ViewSets
router = DefaultRouter()
router.register(r'bookings', views.BookingViewSet, basename='booking')

app_name = 'bookings'

urlpatterns = [
    # Include router URLs
    path('api/v1/', include(router.urls)),
    
    # Additional custom endpoints
    path('api/v1/bookings/<uuid:booking_id>/cancel/', 
         views.CancelBookingView.as_view(), 
         name='cancel-booking'),
    
    path('api/v1/bookings/<uuid:booking_id>/confirm/', 
         views.ConfirmBookingView.as_view(), 
         name='confirm-booking'),
    
    path('api/v1/bookings/availability/', 
         views.CheckAvailabilityView.as_view(), 
         name='check-availability'),
    
    path('api/v1/bookings/pricing/', 
         views.CalculatePricingView.as_view(), 
         name='calculate-pricing'),
    
    path('api/v1/bookings/history/', 
         views.BookingHistoryView.as_view(), 
         name='booking-history'),
    
    path('api/v1/bookings/statistics/', 
         views.BookingStatisticsView.as_view(), 
         name='booking-statistics'),
]
