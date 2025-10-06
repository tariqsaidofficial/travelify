"""
Travelify Configuration Package
"""

# Import Celery app if available
try:
    from .celery import app as celery_app
    __all__ = ('celery_app',)
except ImportError:
    # Celery not configured yet
    pass
