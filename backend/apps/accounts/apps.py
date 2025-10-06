"""
Accounts App Configuration
"""
from django.apps import AppConfig


class AccountsConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'apps.accounts'

    def ready(self):
        # Import here to avoid AppRegistryNotReady error
        from . import signals  # noqa: F401
        from .setup_managers import setup_managers
        setup_managers()
