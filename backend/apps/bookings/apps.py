"""
Bookings App Configuration - Django app configuration for bookings
"""
from django.apps import AppConfig


class BookingsConfig(AppConfig):
    """
    Configuration for the Bookings application
    """
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'apps.bookings'
    verbose_name = 'Bookings'
    
    def ready(self):
        """
        Import signals when the app is ready
        """
        try:
            import apps.bookings.signals  # noqa F401
        except ImportError:
            pass
