"""
Hotels URLs - URL patterns for hotel endpoints
"""
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

# Create router for ViewSets
router = DefaultRouter()
router.register(r'hotels', views.HotelViewSet, basename='hotel')
router.register(r'room-types', views.RoomTypeViewSet, basename='roomtype')
router.register(r'reviews', views.ReviewViewSet, basename='review')
router.register(r'favorites', views.FavoriteViewSet, basename='favorite')
router.register(r'amenities', views.HotelAmenityViewSet, basename='amenity')

app_name = 'hotels'

urlpatterns = [
    # Include router URLs
    path('api/v1/', include(router.urls)),
    
    # Additional custom endpoints
    path('api/v1/hotels/search/', 
         views.HotelSearchView.as_view(), 
         name='hotel-search'),
    
    path('api/v1/hotels/<uuid:hotel_id>/rooms/', 
         views.HotelRoomTypesView.as_view(), 
         name='hotel-rooms'),
    
    path('api/v1/hotels/<uuid:hotel_id>/availability/', 
         views.HotelAvailabilityView.as_view(), 
         name='hotel-availability'),
    
    path('api/v1/hotels/<uuid:hotel_id>/reviews/', 
         views.HotelReviewsView.as_view(), 
         name='hotel-reviews'),
    
    path('api/v1/hotels/<uuid:hotel_id>/favorite/', 
         views.ToggleFavoriteView.as_view(), 
         name='toggle-favorite'),
    
    path('api/v1/hotels/nearby/', 
         views.NearbyHotelsView.as_view(), 
         name='nearby-hotels'),
    
    path('api/v1/hotels/featured/', 
         views.FeaturedHotelsView.as_view(), 
         name='featured-hotels'),
    
    path('api/v1/room-types/<uuid:room_type_id>/availability/', 
         views.RoomTypeAvailabilityView.as_view(), 
         name='room-availability'),
]
