"""
Core Validators - Custom validation functions
"""
import re
import os
from django.core.exceptions import ValidationError
from django.utils.translation import gettext_lazy as _
from django.core.validators import EmailValidator
from PIL import Image


def validate_phone_number(value):
    """
    Validate phone number format
    """
    if not value:
        return
    
    # Remove spaces and special characters
    cleaned = re.sub(r'[^\d+]', '', value)
    
    # Check format: +[country_code][number] or just number
    pattern = r'^\+?1?\d{9,15}$'
    
    if not re.match(pattern, cleaned):
        raise ValidationError(
            _('Enter a valid phone number. Format: +1234567890 or 1234567890'),
            code='invalid_phone'
        )


def validate_strong_password(value):
    """
    Validate password strength
    """
    if len(value) < 8:
        raise ValidationError(
            _('Password must be at least 8 characters long.'),
            code='password_too_short'
        )
    
    if not re.search(r'[A-Z]', value):
        raise ValidationError(
            _('Password must contain at least one uppercase letter.'),
            code='password_no_uppercase'
        )
    
    if not re.search(r'[a-z]', value):
        raise ValidationError(
            _('Password must contain at least one lowercase letter.'),
            code='password_no_lowercase'
        )
    
    if not re.search(r'\d', value):
        raise ValidationError(
            _('Password must contain at least one digit.'),
            code='password_no_digit'
        )
    
    if not re.search(r'[!@#$%^&*(),.?":{}|<>]', value):
        raise ValidationError(
            _('Password must contain at least one special character.'),
            code='password_no_special'
        )


def validate_file_size(value, max_size_mb=5):
    """
    Validate file size
    """
    if value.size > max_size_mb * 1024 * 1024:
        raise ValidationError(
            _('File size cannot exceed %(max_size)s MB.') % {'max_size': max_size_mb},
            code='file_too_large'
        )


def validate_image_file(value):
    """
    Validate image file format and properties
    """
    # Check file extension
    valid_extensions = ['.jpg', '.jpeg', '.png', '.gif', '.webp']
    ext = os.path.splitext(value.name)[1].lower()
    
    if ext not in valid_extensions:
        raise ValidationError(
            _('Unsupported file extension. Allowed: %(extensions)s') % {
                'extensions': ', '.join(valid_extensions)
            },
            code='invalid_extension'
        )
    
    # Check file size (5MB max)
    validate_file_size(value, max_size_mb=5)
    
    # Validate image content
    try:
        img = Image.open(value)
        img.verify()
        
        # Check image dimensions
        if img.width > 4000 or img.height > 4000:
            raise ValidationError(
                _('Image dimensions cannot exceed 4000x4000 pixels.'),
                code='image_too_large'
            )
        
        if img.width < 100 or img.height < 100:
            raise ValidationError(
                _('Image dimensions must be at least 100x100 pixels.'),
                code='image_too_small'
            )
            
    except Exception:
        raise ValidationError(
            _('Invalid image file.'),
            code='invalid_image'
        )


def validate_rating(value):
    """
    Validate rating value (1-5)
    """
    if not (1 <= value <= 5):
        raise ValidationError(
            _('Rating must be between 1 and 5.'),
            code='invalid_rating'
        )


def validate_price(value):
    """
    Validate price value
    """
    if value < 0:
        raise ValidationError(
            _('Price cannot be negative.'),
            code='negative_price'
        )
    
    if value > 999999.99:
        raise ValidationError(
            _('Price cannot exceed 999,999.99.'),
            code='price_too_high'
        )


def validate_currency_code(value):
    """
    Validate currency code (ISO 4217)
    """
    valid_currencies = [
        'USD', 'EUR', 'GBP', 'JPY', 'AUD', 'CAD', 'CHF', 'CNY',
        'SAR', 'AED', 'EGP', 'JOD', 'KWD', 'BHD', 'QAR', 'OMR'
    ]
    
    if value.upper() not in valid_currencies:
        raise ValidationError(
            _('Invalid currency code. Supported: %(currencies)s') % {
                'currencies': ', '.join(valid_currencies)
            },
            code='invalid_currency'
        )
