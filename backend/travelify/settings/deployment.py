"""
Deployment and Installation Configuration Settings
"""
import os
from pathlib import Path

# Build paths inside the project like this: BASE_DIR / 'subdir'.
BASE_DIR = Path(__file__).resolve().parent.parent.parent

# Application Information
APP_INFO = {
    'NAME': 'Travelify',
    'VERSION': '1.0.0',
    'DESCRIPTION': 'Complete Travel Booking and Management Platform',
    'AUTHOR': 'Travelify Team',
    'LICENSE': 'Proprietary',
    'SUPPORT_EMAIL': os.environ.get('SUPPORT_EMAIL', 'support@travelify.com'),
    'ADMIN_EMAIL': os.environ.get('ADMIN_EMAIL', 'admin@travelify.com'),
    'COMPANY_NAME': os.environ.get('COMPANY_NAME', 'Travelify Inc.'),
    'WEBSITE': os.environ.get('COMPANY_WEBSITE', 'https://travelify.com'),
}

# Installation Configuration
INSTALLATION = {
    'SETUP_COMPLETED': os.environ.get('SETUP_COMPLETED', 'False').lower() == 'true',
    'INSTALLATION_DATE': os.environ.get('INSTALLATION_DATE', ''),
    'INSTALLATION_ID': os.environ.get('INSTALLATION_ID', ''),
    'LICENSE_KEY': os.environ.get('LICENSE_KEY', ''),
    'ENVIRONMENT': os.environ.get('ENVIRONMENT', 'development'),  # development, staging, production
    'DEPLOYMENT_TYPE': os.environ.get('DEPLOYMENT_TYPE', 'standalone'),  # standalone, cluster, cloud
}

# Server Configuration
SERVER_CONFIG = {
    'HOST': os.environ.get('HOST', 'localhost'),
    'PORT': int(os.environ.get('PORT', 8000)),
    'PROTOCOL': os.environ.get('PROTOCOL', 'http'),
    'DOMAIN': os.environ.get('DOMAIN', 'localhost'),
    'SITE_URL': os.environ.get('SITE_URL', 'http://localhost:8000'),
    'API_BASE_URL': os.environ.get('API_BASE_URL', 'http://localhost:8000/api/v1'),
    'ADMIN_URL': os.environ.get('ADMIN_URL', '/admin/'),
    'MEDIA_URL_BASE': os.environ.get('MEDIA_URL_BASE', '/media/'),
    'STATIC_URL_BASE': os.environ.get('STATIC_URL_BASE', '/static/'),
}

# Database Configuration Templates
DATABASE_TEMPLATES = {
    'sqlite': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    },
    'postgresql': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': os.environ.get('DB_NAME', 'travelify_db'),
        'USER': os.environ.get('DB_USER', 'travelify_user'),
        'PASSWORD': os.environ.get('DB_PASSWORD', ''),
        'HOST': os.environ.get('DB_HOST', 'localhost'),
        'PORT': os.environ.get('DB_PORT', '5432'),
        'OPTIONS': {
            'sslmode': os.environ.get('DB_SSLMODE', 'prefer'),
        },
    },
    'mysql': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': os.environ.get('DB_NAME', 'travelify_db'),
        'USER': os.environ.get('DB_USER', 'travelify_user'),
        'PASSWORD': os.environ.get('DB_PASSWORD', ''),
        'HOST': os.environ.get('DB_HOST', 'localhost'),
        'PORT': os.environ.get('DB_PORT', '3306'),
        'OPTIONS': {
            'charset': 'utf8mb4',
            'init_command': "SET sql_mode='STRICT_TRANS_TABLES'",
        },
    }
}

# Cache Configuration Templates
CACHE_TEMPLATES = {
    'redis': {
        'BACKEND': 'django_redis.cache.RedisCache',
        'LOCATION': os.environ.get('REDIS_URL', 'redis://127.0.0.1:6379/1'),
        'OPTIONS': {
            'CLIENT_CLASS': 'django_redis.client.DefaultClient',
            'CONNECTION_POOL_KWARGS': {
                'max_connections': 50,
                'retry_on_timeout': True,
            }
        },
        'KEY_PREFIX': 'travelify',
        'TIMEOUT': 300,
        'VERSION': 1,
    },
    'memcached': {
        'BACKEND': 'django.core.cache.backends.memcached.PyMemcacheCache',
        'LOCATION': os.environ.get('MEMCACHED_URL', '127.0.0.1:11211'),
        'TIMEOUT': 300,
        'OPTIONS': {
            'MAX_ENTRIES': 1000,
            'CULL_FREQUENCY': 3,
        }
    },
    'dummy': {
        'BACKEND': 'django.core.cache.backends.dummy.DummyCache',
    }
}

# Email Configuration Templates
EMAIL_TEMPLATES = {
    'smtp': {
        'EMAIL_BACKEND': 'django.core.mail.backends.smtp.EmailBackend',
        'EMAIL_HOST': os.environ.get('EMAIL_HOST', 'smtp.gmail.com'),
        'EMAIL_PORT': int(os.environ.get('EMAIL_PORT', 587)),
        'EMAIL_USE_TLS': os.environ.get('EMAIL_USE_TLS', 'True').lower() == 'true',
        'EMAIL_USE_SSL': os.environ.get('EMAIL_USE_SSL', 'False').lower() == 'true',
        'EMAIL_HOST_USER': os.environ.get('EMAIL_HOST_USER', ''),
        'EMAIL_HOST_PASSWORD': os.environ.get('EMAIL_HOST_PASSWORD', ''),
        'DEFAULT_FROM_EMAIL': os.environ.get('DEFAULT_FROM_EMAIL', 'noreply@travelify.com'),
        'SERVER_EMAIL': os.environ.get('SERVER_EMAIL', 'server@travelify.com'),
    },
    'sendgrid': {
        'EMAIL_BACKEND': 'sendgrid_backend.SendgridBackend',
        'SENDGRID_API_KEY': os.environ.get('SENDGRID_API_KEY', ''),
        'SENDGRID_SANDBOX_MODE_IN_DEBUG': os.environ.get('DEBUG', 'True').lower() == 'true',
        'DEFAULT_FROM_EMAIL': os.environ.get('DEFAULT_FROM_EMAIL', 'noreply@travelify.com'),
    },
    'mailgun': {
        'EMAIL_BACKEND': 'django_mailgun.MailgunBackend',
        'MAILGUN_ACCESS_KEY': os.environ.get('MAILGUN_ACCESS_KEY', ''),
        'MAILGUN_SERVER_NAME': os.environ.get('MAILGUN_SERVER_NAME', ''),
        'DEFAULT_FROM_EMAIL': os.environ.get('DEFAULT_FROM_EMAIL', 'noreply@travelify.com'),
    }
}

# File Storage Configuration
STORAGE_TEMPLATES = {
    'local': {
        'DEFAULT_FILE_STORAGE': 'django.core.files.storage.FileSystemStorage',
        'MEDIA_ROOT': BASE_DIR / 'media',
        'MEDIA_URL': '/media/',
    },
    'aws_s3': {
        'DEFAULT_FILE_STORAGE': 'storages.backends.s3boto3.S3Boto3Storage',
        'STATICFILES_STORAGE': 'storages.backends.s3boto3.S3StaticStorage',
        'AWS_ACCESS_KEY_ID': os.environ.get('AWS_ACCESS_KEY_ID', ''),
        'AWS_SECRET_ACCESS_KEY': os.environ.get('AWS_SECRET_ACCESS_KEY', ''),
        'AWS_STORAGE_BUCKET_NAME': os.environ.get('AWS_STORAGE_BUCKET_NAME', ''),
        'AWS_S3_REGION_NAME': os.environ.get('AWS_S3_REGION_NAME', 'us-east-1'),
        'AWS_S3_CUSTOM_DOMAIN': os.environ.get('AWS_S3_CUSTOM_DOMAIN', ''),
        'AWS_DEFAULT_ACL': 'public-read',
        'AWS_S3_OBJECT_PARAMETERS': {
            'CacheControl': 'max-age=86400',
        },
    },
    'google_cloud': {
        'DEFAULT_FILE_STORAGE': 'storages.backends.gcloud.GoogleCloudStorage',
        'GS_BUCKET_NAME': os.environ.get('GS_BUCKET_NAME', ''),
        'GS_PROJECT_ID': os.environ.get('GS_PROJECT_ID', ''),
        'GS_CREDENTIALS': os.environ.get('GOOGLE_APPLICATION_CREDENTIALS', ''),
        'GS_DEFAULT_ACL': 'publicRead',
    }
}

# Monitoring and Logging
MONITORING_CONFIG = {
    'SENTRY_DSN': os.environ.get('SENTRY_DSN', ''),
    'SENTRY_ENVIRONMENT': os.environ.get('SENTRY_ENVIRONMENT', 'development'),
    'SENTRY_TRACES_SAMPLE_RATE': float(os.environ.get('SENTRY_TRACES_SAMPLE_RATE', '0.1')),
    'LOG_LEVEL': os.environ.get('LOG_LEVEL', 'INFO'),
    'LOG_TO_FILE': os.environ.get('LOG_TO_FILE', 'True').lower() == 'true',
    'LOG_FILE_PATH': os.environ.get('LOG_FILE_PATH', 'logs/travelify.log'),
    'LOG_MAX_SIZE': int(os.environ.get('LOG_MAX_SIZE', 10485760)),  # 10MB
    'LOG_BACKUP_COUNT': int(os.environ.get('LOG_BACKUP_COUNT', 5)),
    'ENABLE_DEBUG_TOOLBAR': os.environ.get('DEBUG', 'True').lower() == 'true' and os.environ.get('ENABLE_DEBUG_TOOLBAR', 'True').lower() == 'true',
}

# Security Configuration
SECURITY_CONFIG = {
    'SECRET_KEY': os.environ.get('SECRET_KEY', 'django-insecure-change-me-in-production'),
    'ALLOWED_HOSTS': os.environ.get('ALLOWED_HOSTS', 'localhost,127.0.0.1').split(','),
    'CORS_ALLOWED_ORIGINS': os.environ.get('CORS_ALLOWED_ORIGINS', 'http://localhost:3000,http://127.0.0.1:3000').split(','),
    'CSRF_TRUSTED_ORIGINS': os.environ.get('CSRF_TRUSTED_ORIGINS', 'http://localhost:3000,http://127.0.0.1:3000').split(','),
    'SECURE_SSL_REDIRECT': os.environ.get('SECURE_SSL_REDIRECT', 'False').lower() == 'true',
    'SECURE_HSTS_SECONDS': int(os.environ.get('SECURE_HSTS_SECONDS', 31536000)),  # 1 year
    'SECURE_HSTS_INCLUDE_SUBDOMAINS': os.environ.get('SECURE_HSTS_INCLUDE_SUBDOMAINS', 'True').lower() == 'true',
    'SECURE_HSTS_PRELOAD': os.environ.get('SECURE_HSTS_PRELOAD', 'True').lower() == 'true',
    'SESSION_COOKIE_SECURE': os.environ.get('SESSION_COOKIE_SECURE', 'False').lower() == 'true',
    'CSRF_COOKIE_SECURE': os.environ.get('CSRF_COOKIE_SECURE', 'False').lower() == 'true',
    'X_FRAME_OPTIONS': os.environ.get('X_FRAME_OPTIONS', 'DENY'),
}

# Performance Configuration
PERFORMANCE_CONFIG = {
    'USE_GZIP': os.environ.get('USE_GZIP', 'True').lower() == 'true',
    'GZIP_LEVEL': int(os.environ.get('GZIP_LEVEL', 6)),
    'USE_ETAGS': os.environ.get('USE_ETAGS', 'True').lower() == 'true',
    'CACHE_MIDDLEWARE_SECONDS': int(os.environ.get('CACHE_MIDDLEWARE_SECONDS', 600)),
    'DATABASE_CONN_MAX_AGE': int(os.environ.get('DATABASE_CONN_MAX_AGE', 600)),
    'DATABASE_POOL_SIZE': int(os.environ.get('DATABASE_POOL_SIZE', 20)),
    'CELERY_WORKER_CONCURRENCY': int(os.environ.get('CELERY_WORKER_CONCURRENCY', 4)),
    'CELERY_TASK_SOFT_TIME_LIMIT': int(os.environ.get('CELERY_TASK_SOFT_TIME_LIMIT', 300)),
    'CELERY_TASK_TIME_LIMIT': int(os.environ.get('CELERY_TASK_TIME_LIMIT', 600)),
}

# Backup Configuration
BACKUP_CONFIG = {
    'ENABLE_AUTO_BACKUP': os.environ.get('ENABLE_AUTO_BACKUP', 'True').lower() == 'true',
    'BACKUP_SCHEDULE': os.environ.get('BACKUP_SCHEDULE', 'daily'),  # hourly, daily, weekly
    'BACKUP_RETENTION_DAYS': int(os.environ.get('BACKUP_RETENTION_DAYS', 30)),
    'BACKUP_STORAGE_TYPE': os.environ.get('BACKUP_STORAGE_TYPE', 'local'),  # local, s3, gcs
    'BACKUP_ENCRYPTION': os.environ.get('BACKUP_ENCRYPTION', 'True').lower() == 'true',
    'BACKUP_COMPRESSION': os.environ.get('BACKUP_COMPRESSION', 'True').lower() == 'true',
    'BACKUP_NOTIFICATION': os.environ.get('BACKUP_NOTIFICATION', 'True').lower() == 'true',
}

# API Configuration
API_CONFIG = {
    'API_VERSION': 'v1',
    'API_TITLE': 'Travelify API',
    'API_DESCRIPTION': 'Complete Travel Booking and Management Platform API',
    'API_CONTACT_EMAIL': 'api@travelify.com',
    'API_LICENSE_NAME': 'Proprietary',
    'ENABLE_API_DOCS': os.environ.get('ENABLE_API_DOCS', 'True').lower() == 'true',
    'API_RATE_LIMIT': os.environ.get('API_RATE_LIMIT', '1000/hour'),
    'API_THROTTLE_ANON': os.environ.get('API_THROTTLE_ANON', '100/hour'),
    'API_THROTTLE_USER': os.environ.get('API_THROTTLE_USER', '1000/hour'),
    'API_PAGE_SIZE': int(os.environ.get('API_PAGE_SIZE', 20)),
    'API_MAX_PAGE_SIZE': int(os.environ.get('API_MAX_PAGE_SIZE', 100)),
}

# Feature Flags
FEATURE_FLAGS = {
    'ENABLE_HOTELS': os.environ.get('ENABLE_HOTELS', 'True').lower() == 'true',
    'ENABLE_BOOKINGS': os.environ.get('ENABLE_BOOKINGS', 'True').lower() == 'true',
    'ENABLE_PAYMENTS': os.environ.get('ENABLE_PAYMENTS', 'True').lower() == 'true',
    'ENABLE_LOYALTY': os.environ.get('ENABLE_LOYALTY', 'True').lower() == 'true',
    'ENABLE_NOTIFICATIONS': os.environ.get('ENABLE_NOTIFICATIONS', 'True').lower() == 'true',
    'ENABLE_COMMERCE': os.environ.get('ENABLE_COMMERCE', 'True').lower() == 'true',
    'ENABLE_ANALYTICS': os.environ.get('ENABLE_ANALYTICS', 'True').lower() == 'true',
    'ENABLE_REVIEWS': os.environ.get('ENABLE_REVIEWS', 'True').lower() == 'true',
    'ENABLE_CHAT_SUPPORT': os.environ.get('ENABLE_CHAT_SUPPORT', 'False').lower() == 'true',
    'ENABLE_MULTI_LANGUAGE': os.environ.get('ENABLE_MULTI_LANGUAGE', 'True').lower() == 'true',
    'ENABLE_MULTI_CURRENCY': os.environ.get('ENABLE_MULTI_CURRENCY', 'True').lower() == 'true',
}

# Maintenance Mode
MAINTENANCE_CONFIG = {
    'MAINTENANCE_MODE': os.environ.get('MAINTENANCE_MODE', 'False').lower() == 'true',
    'MAINTENANCE_MESSAGE': os.environ.get('MAINTENANCE_MESSAGE', 'System is under maintenance. Please try again later.'),
    'MAINTENANCE_ALLOWED_IPS': os.environ.get('MAINTENANCE_ALLOWED_IPS', '127.0.0.1,localhost').split(','),
    'MAINTENANCE_BYPASS_KEY': os.environ.get('MAINTENANCE_BYPASS_KEY', ''),
}

# Health Check Configuration
HEALTH_CHECK_CONFIG = {
    'ENABLE_HEALTH_CHECKS': os.environ.get('ENABLE_HEALTH_CHECKS', 'True').lower() == 'true',
    'HEALTH_CHECK_ENDPOINTS': [
        'database',
        'cache',
        'celery',
        'storage',
        'email',
    ],
    'HEALTH_CHECK_TIMEOUT': int(os.environ.get('HEALTH_CHECK_TIMEOUT', 30)),
    'HEALTH_CHECK_INTERVAL': int(os.environ.get('HEALTH_CHECK_INTERVAL', 60)),
}
