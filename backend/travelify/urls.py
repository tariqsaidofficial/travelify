"""
Travelify URL Configuration - Main URL routing
"""
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.http import JsonResponse
from drf_spectacular.views import (
    SpectacularAPIView,
    SpectacularRedocView,
    SpectacularSwaggerView,
)


def health_check(request):
    """Simple health check endpoint"""
    return JsonResponse({
        'status': 'healthy',
        'message': 'Travelify API is running',
        'version': '1.0.0'
    })


# API v1 URL patterns
api_v1_patterns = [
    # Authentication and user management
    path('auth/', include('apps.accounts.urls')),
    
    # Hotels management
    path('hotels/', include('apps.hotels.urls')),
    
    # Bookings management
    path('bookings/', include('apps.bookings.urls')),
    
    # Commerce/Products
    path('products/', include('apps.commerce.urls')),
    
    # Payments
    path('payments/', include('apps.payments.urls')),
    
    # Loyalty system
    path('loyalty/', include('apps.loyalty.urls')),
    
    # Notifications
    path('notifications/', include('apps.notifications.urls')),
]

urlpatterns = [
    # Admin interface
    path('admin/', admin.site.urls),
    
    # Health check
    path('health/', health_check, name='health_check'),
    
    # API v1
    path('api/v1/', include(api_v1_patterns)),
    
    # API Documentation
    path('api/schema/', SpectacularAPIView.as_view(), name='schema'),
    path('api/docs/', SpectacularSwaggerView.as_view(url_name='schema'), name='swagger-ui'),
    path('api/redoc/', SpectacularRedocView.as_view(url_name='schema'), name='redoc'),
]

# Serve media files in development
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
    
    # Django Debug Toolbar URLs
    import debug_toolbar
    urlpatterns = [
        path('__debug__/', include(debug_toolbar.urls)),
    ] + urlpatterns

# Custom error handlers
handler404 = 'core.views.handler404'
handler500 = 'core.views.handler500'
