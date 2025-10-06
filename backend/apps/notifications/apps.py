"""
Notifications App Configuration - Django app configuration for notifications
"""
from django.apps import AppConfig


class NotificationsConfig(AppConfig):
    """
    Configuration for the Notifications application
    """
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'apps.notifications'
    verbose_name = 'Notifications'
    
    def ready(self):
        """
        Import signals when the app is ready
        """
        try:
            import apps.notifications.signals  # noqa F401
        except ImportError:
            pass
