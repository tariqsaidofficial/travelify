"""
Django Settings Package - Environment-based settings loader
"""
import os

# Determine which settings to use based on environment
environment = os.environ.get('DJANGO_ENVIRONMENT', 'development')

if environment == 'production':
    from .production import *
elif environment == 'testing':
    from .testing import *
else:
    from .development import *

# Make environment available
ENVIRONMENT = environment
