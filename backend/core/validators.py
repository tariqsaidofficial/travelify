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


def validate_profile_picture(value):
    """
    Validate profile picture
    """
    validate_image_file(value)
    
    # Additional validation for profile pictures
    validate_file_size(value, max_size_mb=2)  # Smaller size for profiles


def validate_hotel_image(value):
    """
    Validate hotel image
    """
    validate_image_file(value)
    
    # Additional validation for hotel images
    try:
        img = Image.open(value)
        img.verify()
        
        # Hotel images should be landscape oriented
        if img.height > img.width:
            raise ValidationError(
                _('Hotel images should be landscape oriented (width > height).'),
                code='invalid_orientation'
            )
            
    except Exception:
        raise ValidationError(
            _('Invalid hotel image file.'),
            code='invalid_hotel_image'
        )


def validate_product_image(value):
    """
    Validate product image
    """
    validate_image_file(value)
    
    # Additional validation for product images
    validate_file_size(value, max_size_mb=3)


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


def validate_percentage(value):
    """
    Validate percentage value (0-100)
    """
    if not (0 <= value <= 100):
        raise ValidationError(
            _('Percentage must be between 0 and 100.'),
            code='invalid_percentage'
        )


def validate_coordinates(latitude, longitude):
    """
    Validate GPS coordinates
    """
    if not (-90 <= latitude <= 90):
        raise ValidationError(
            _('Latitude must be between -90 and 90.'),
            code='invalid_latitude'
        )
    
    if not (-180 <= longitude <= 180):
        raise ValidationError(
            _('Longitude must be between -180 and 180.'),
            code='invalid_longitude'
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


def validate_language_code(value):
    """
    Validate language code (ISO 639-1)
    """
    valid_languages = [
        'en', 'ar', 'fr', 'es', 'de', 'it', 'pt', 'ru', 'ja', 'ko', 'zh'
    ]
    
    if value.lower() not in valid_languages:
        raise ValidationError(
            _('Invalid language code. Supported: %(languages)s') % {
                'languages': ', '.join(valid_languages)
            },
            code='invalid_language'
        )


def validate_slug(value):
    """
    Validate URL slug format
    """
    pattern = r'^[a-z0-9]+(?:-[a-z0-9]+)*$'
    
    if not re.match(pattern, value):
        raise ValidationError(
            _('Slug must contain only lowercase letters, numbers, and hyphens.'),
            code='invalid_slug'
        )


def validate_hex_color(value):
    """
    Validate hex color code
    """
    pattern = r'^#([A-Fa-f0-9]{6}|[A-Fa-f0-9]{3})$'
    
    if not re.match(pattern, value):
        raise ValidationError(
            _('Enter a valid hex color code (e.g., #FF0000 or #F00).'),
            code='invalid_hex_color'
        )
