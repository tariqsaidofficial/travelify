"""
Hotels App Configuration - Django app configuration for hotels
"""
from django.apps import AppConfig


class HotelsConfig(AppConfig):
    """
    Configuration for the Hotels application
    """
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'apps.hotels'
    verbose_name = 'Hotels'
    
    def ready(self):
        """
        Import signals when the app is ready
        """
        try:
            import apps.hotels.signals  # noqa F401
        except ImportError:
            pass
