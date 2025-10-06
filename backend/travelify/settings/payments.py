"""
Payment Gateway Configuration Settings
"""
import os
from django.conf import settings

# Stripe Configuration
STRIPE_SETTINGS = {
    'PUBLISHABLE_KEY': os.environ.get('STRIPE_PUBLISHABLE_KEY', 'pk_test_...'),
    'SECRET_KEY': os.environ.get('STRIPE_SECRET_KEY', 'sk_test_...'),
    'WEBHOOK_SECRET': os.environ.get('STRIPE_WEBHOOK_SECRET', 'whsec_...'),
    'API_VERSION': '2023-10-16',
    'CURRENCY': 'USD',
    'CAPTURE_METHOD': 'automatic',  # automatic or manual
    'CONFIRMATION_METHOD': 'automatic',  # automatic or manual
    'PAYMENT_METHOD_TYPES': ['card', 'apple_pay', 'google_pay'],
    'SETUP_FUTURE_USAGE': 'off_session',  # on_session, off_session, or None
}

# PayPal Configuration
PAYPAL_SETTINGS = {
    'CLIENT_ID': os.environ.get('PAYPAL_CLIENT_ID', 'your_paypal_client_id'),
    'CLIENT_SECRET': os.environ.get('PAYPAL_CLIENT_SECRET', 'your_paypal_client_secret'),
    'MODE': os.environ.get('PAYPAL_MODE', 'sandbox'),  # sandbox or live
    'WEBHOOK_ID': os.environ.get('PAYPAL_WEBHOOK_ID', 'your_webhook_id'),
    'CURRENCY': 'USD',
    'INTENT': 'CAPTURE',  # CAPTURE or AUTHORIZE
    'RETURN_URL': f"{os.environ.get('SITE_URL', 'http://localhost:8001')}/api/v1/payments/paypal/return/",
    'CANCEL_URL': f"{os.environ.get('SITE_URL', 'http://localhost:8001')}/api/v1/payments/paypal/cancel/",
}

# Square Configuration
SQUARE_SETTINGS = {
    'APPLICATION_ID': os.environ.get('SQUARE_APPLICATION_ID', 'your_square_app_id'),
    'ACCESS_TOKEN': os.environ.get('SQUARE_ACCESS_TOKEN', 'your_square_access_token'),
    'ENVIRONMENT': os.environ.get('SQUARE_ENVIRONMENT', 'sandbox'),  # sandbox or production
    'WEBHOOK_SIGNATURE_KEY': os.environ.get('SQUARE_WEBHOOK_SIGNATURE_KEY', 'your_webhook_key'),
    'LOCATION_ID': os.environ.get('SQUARE_LOCATION_ID', 'your_location_id'),
    'CURRENCY': 'USD',
}

# Apple Pay Configuration
APPLE_PAY_SETTINGS = {
    'MERCHANT_ID': os.environ.get('APPLE_PAY_MERCHANT_ID', 'merchant.com.yourapp'),
    'MERCHANT_CERTIFICATE': os.environ.get('APPLE_PAY_MERCHANT_CERT_PATH', ''),
    'MERCHANT_KEY': os.environ.get('APPLE_PAY_MERCHANT_KEY_PATH', ''),
    'MERCHANT_KEY_PASSWORD': os.environ.get('APPLE_PAY_MERCHANT_KEY_PASSWORD', ''),
    'PROCESSING_CERTIFICATE': os.environ.get('APPLE_PAY_PROCESSING_CERT_PATH', ''),
    'PROCESSING_KEY': os.environ.get('APPLE_PAY_PROCESSING_KEY_PATH', ''),
}

# Google Pay Configuration
GOOGLE_PAY_SETTINGS = {
    'MERCHANT_ID': os.environ.get('GOOGLE_PAY_MERCHANT_ID', 'your_google_merchant_id'),
    'MERCHANT_NAME': os.environ.get('GOOGLE_PAY_MERCHANT_NAME', 'Travelify'),
    'GATEWAY': 'stripe',  # stripe, square, etc.
    'GATEWAY_MERCHANT_ID': os.environ.get('GOOGLE_PAY_GATEWAY_MERCHANT_ID', ''),
    'ENVIRONMENT': os.environ.get('GOOGLE_PAY_ENVIRONMENT', 'TEST'),  # TEST or PRODUCTION
}

# Payment Processing Configuration
PAYMENT_PROCESSING = {
    'DEFAULT_CURRENCY': 'USD',
    'SUPPORTED_CURRENCIES': ['USD', 'EUR', 'GBP', 'SAR', 'AED', 'KWD', 'QAR', 'BHD', 'OMR'],
    'CURRENCY_EXCHANGE_API': os.environ.get('CURRENCY_EXCHANGE_API_KEY', ''),
    'AUTO_CAPTURE': True,
    'CAPTURE_DELAY_HOURS': 24,  # Hours to wait before auto-capture
    'REFUND_POLICY_DAYS': 30,  # Days within which refunds are allowed
    'PARTIAL_REFUNDS_ENABLED': True,
    'CHARGEBACK_PROTECTION': True,
    'FRAUD_DETECTION': True,
    'MINIMUM_AMOUNT': {
        'USD': 0.50,
        'EUR': 0.50,
        'GBP': 0.30,
        'SAR': 2.00,
        'AED': 2.00,
    },
    'MAXIMUM_AMOUNT': {
        'USD': 999999.99,
        'EUR': 999999.99,
        'GBP': 999999.99,
        'SAR': 999999.99,
        'AED': 999999.99,
    },
}

# Webhook Configuration
WEBHOOK_SETTINGS = {
    'STRIPE_ENDPOINT': '/api/v1/payments/webhooks/stripe/',
    'PAYPAL_ENDPOINT': '/api/v1/payments/webhooks/paypal/',
    'SQUARE_ENDPOINT': '/api/v1/payments/webhooks/square/',
    'TIMEOUT_SECONDS': 30,
    'RETRY_ATTEMPTS': 3,
    'RETRY_DELAY_SECONDS': 5,
    'VERIFY_SIGNATURES': True,
    'LOG_WEBHOOKS': True,
}

# Security Configuration
PAYMENT_SECURITY = {
    'ENCRYPT_CARD_DATA': True,
    'ENCRYPTION_KEY': os.environ.get('PAYMENT_ENCRYPTION_KEY', ''),
    'TOKEN_EXPIRY_MINUTES': 15,
    'MAX_PAYMENT_ATTEMPTS': 3,
    'LOCKOUT_DURATION_MINUTES': 30,
    'REQUIRE_CVV': True,
    'REQUIRE_ZIP_CODE': True,
    'ENABLE_3D_SECURE': True,
    'FRAUD_SCORE_THRESHOLD': 75,  # 0-100, higher = more strict
}

# Notification Configuration
PAYMENT_NOTIFICATIONS = {
    'SEND_PAYMENT_CONFIRMATIONS': True,
    'SEND_REFUND_NOTIFICATIONS': True,
    'SEND_FAILURE_ALERTS': True,
    'ADMIN_EMAIL_ALERTS': True,
    'SMS_NOTIFICATIONS': False,  # Requires SMS service setup
    'PUSH_NOTIFICATIONS': True,
    'EMAIL_TEMPLATES': {
        'PAYMENT_SUCCESS': 'emails/payment_success.html',
        'PAYMENT_FAILED': 'emails/payment_failed.html',
        'REFUND_PROCESSED': 'emails/refund_processed.html',
        'CHARGEBACK_ALERT': 'emails/chargeback_alert.html',
    }
}

# Loyalty Points Integration
PAYMENT_LOYALTY = {
    'EARN_POINTS_ON_PAYMENT': True,
    'POINTS_PER_DOLLAR': 1,  # Points earned per dollar spent
    'ALLOW_POINTS_PAYMENT': True,
    'POINTS_TO_DOLLAR_RATIO': 100,  # 100 points = $1
    'MINIMUM_POINTS_REDEMPTION': 500,
    'MAXIMUM_POINTS_PERCENTAGE': 50,  # Max 50% of payment can be points
}

# Reporting and Analytics
PAYMENT_ANALYTICS = {
    'TRACK_CONVERSION_RATES': True,
    'TRACK_ABANDONMENT': True,
    'GENERATE_DAILY_REPORTS': True,
    'GENERATE_MONTHLY_REPORTS': True,
    'EXPORT_FORMATS': ['CSV', 'PDF', 'XLSX'],
    'RETENTION_DAYS': 2555,  # 7 years for financial records
    'ANONYMIZE_AFTER_DAYS': 365,  # Anonymize personal data after 1 year
}

# Testing Configuration
PAYMENT_TESTING = {
    'ENABLE_TEST_MODE': settings.DEBUG,
    'TEST_CARD_NUMBERS': {
        'VISA_SUCCESS': '4242424242424242',
        'VISA_DECLINE': '4000000000000002',
        'MASTERCARD_SUCCESS': '5555555555554444',
        'AMEX_SUCCESS': '378282246310005',
    },
    'TEST_WEBHOOKS': settings.DEBUG,
    'MOCK_EXTERNAL_APIS': settings.DEBUG,
}

# Rate Limiting
PAYMENT_RATE_LIMITS = {
    'PAYMENTS_PER_MINUTE': 10,
    'PAYMENTS_PER_HOUR': 100,
    'PAYMENTS_PER_DAY': 1000,
    'REFUNDS_PER_DAY': 50,
    'WEBHOOK_CALLS_PER_MINUTE': 100,
}

# Compliance and Regulations
PAYMENT_COMPLIANCE = {
    'PCI_DSS_COMPLIANT': True,
    'GDPR_COMPLIANT': True,
    'SOX_COMPLIANT': True,
    'DATA_RESIDENCY': 'US',  # US, EU, etc.
    'AUDIT_LOGGING': True,
    'ENCRYPT_LOGS': True,
    'LOG_RETENTION_DAYS': 2555,  # 7 years
}
