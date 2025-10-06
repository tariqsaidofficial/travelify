"""
Core App Configuration - Django app configuration for core functionality
"""
from django.apps import AppConfig


class CoreConfig(AppConfig):
    """
    Configuration for the Core application
    """
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'core'
    verbose_name = 'Core'
    
    def ready(self):
        """
        Import signals when the app is ready
        """
        try:
            import core.signals  # noqa F401
        except ImportError:
            pass
