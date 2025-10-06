"""
Commerce App Configuration - Django app configuration for commerce
"""
from django.apps import AppConfig


class CommerceConfig(AppConfig):
    """
    Configuration for the Commerce application
    """
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'apps.commerce'
    verbose_name = 'E-Commerce'
    
    def ready(self):
        """
        Import signals when the app is ready
        """
        try:
            import apps.commerce.signals  # noqa F401
        except ImportError:
            pass
