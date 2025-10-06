"""
Payments App Configuration - Django app configuration for payments
"""
from django.apps import AppConfig


class PaymentsConfig(AppConfig):
    """
    Configuration for the Payments application
    """
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'apps.payments'
    verbose_name = 'Payments'
    
    def ready(self):
        """
        Import signals when the app is ready
        """
        try:
            import apps.payments.signals  # noqa F401
        except ImportError:
            pass
