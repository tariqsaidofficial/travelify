"""
Core Helper Functions - Utility functions for common operations
"""
import random
import string
import uuid
from datetime import datetime, timedelta
from typing import Any, Dict, Optional, List
from django.core.mail import send_mail
from django.conf import settings
from django.utils import timezone
from rest_framework.response import Response
from rest_framework import status


def success_response(
    data: Any = None,
    message: str = "Success",
    status_code: int = status.HTTP_200_OK,
    metadata: Optional[Dict] = None
) -> Response:
    """
    Create a standardized success response
    """
    response_data = {
        'success': True,
        'message': message,
        'data': data,
    }
    
    if metadata:
        response_data['metadata'] = metadata
    
    return Response(response_data, status=status_code)


def error_response(
    message: str = "An error occurred",
    errors: Optional[Dict] = None,
    status_code: int = status.HTTP_400_BAD_REQUEST,
    metadata: Optional[Dict] = None
) -> Response:
    """
    Create a standardized error response
    """
    response_data = {
        'success': False,
        'message': message,
    }
    
    if errors:
        response_data['errors'] = errors
    
    if metadata:
        response_data['metadata'] = metadata
    
    return Response(response_data, status=status_code)


def paginated_response(
    data: List[Any],
    count: int,
    page: int,
    page_size: int,
    message: str = "Data retrieved successfully"
) -> Dict:
    """
    Create a standardized paginated response
    """
    total_pages = (count + page_size - 1) // page_size
    
    return {
        'success': True,
        'message': message,
        'data': data,
        'pagination': {
            'count': count,
            'total_pages': total_pages,
            'current_page': page,
            'page_size': page_size,
            'has_next': page < total_pages,
            'has_previous': page > 1,
        }
    }


def generate_unique_code(
    length: int = 8,
    prefix: str = "",
    suffix: str = "",
    use_digits: bool = True,
    use_uppercase: bool = True,
    use_lowercase: bool = False
) -> str:
    """
    Generate a unique code with specified format
    """
    characters = ""
    
    if use_digits:
        characters += string.digits
    if use_uppercase:
        characters += string.ascii_uppercase
    if use_lowercase:
        characters += string.ascii_lowercase
    
    if not characters:
        characters = string.digits + string.ascii_uppercase
    
    code = ''.join(random.choices(characters, k=length))
    return f"{prefix}{code}{suffix}"


def generate_booking_number() -> str:
    """
    Generate a unique booking number
    """
    timestamp = datetime.now().strftime("%Y%m%d")
    random_part = generate_unique_code(6, use_lowercase=False)
    return f"TRV{timestamp}{random_part}"


def generate_order_number() -> str:
    """
    Generate a unique order number
    """
    timestamp = datetime.now().strftime("%Y%m%d")
    random_part = generate_unique_code(6, use_lowercase=False)
    return f"ORD{timestamp}{random_part}"


def send_notification_email(
    subject: str,
    message: str,
    recipient_list: List[str],
    from_email: Optional[str] = None,
    html_message: Optional[str] = None
) -> bool:
    """
    Send notification email
    """
    try:
        from_email = from_email or settings.DEFAULT_FROM_EMAIL
        
        send_mail(
            subject=subject,
            message=message,
            from_email=from_email,
            recipient_list=recipient_list,
            html_message=html_message,
            fail_silently=False
        )
        return True
    except Exception as e:
        # Log the error
        import logging
        logger = logging.getLogger(__name__)
        logger.error(f"Failed to send email: {e}")
        return False


def calculate_distance(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    """
    Calculate distance between two coordinates using Haversine formula
    Returns distance in kilometers
    """
    import math
    
    # Convert latitude and longitude from degrees to radians
    lat1, lon1, lat2, lon2 = map(math.radians, [lat1, lon1, lat2, lon2])
    
    # Haversine formula
    dlat = lat2 - lat1
    dlon = lon2 - lon1
    a = math.sin(dlat/2)**2 + math.cos(lat1) * math.cos(lat2) * math.sin(dlon/2)**2
    c = 2 * math.asin(math.sqrt(a))
    
    # Radius of earth in kilometers
    r = 6371
    
    return c * r


def format_currency(amount: float, currency: str = "USD") -> str:
    """
    Format currency amount
    """
    currency_symbols = {
        'USD': '$',
        'EUR': '€',
        'SAR': 'ر.س',
        'AED': 'د.إ',
        'EGP': 'ج.م',
    }
    
    symbol = currency_symbols.get(currency, currency)
    return f"{symbol}{amount:,.2f}"


def validate_phone_number(phone: str) -> bool:
    """
    Validate phone number format
    """
    import re
    pattern = r'^\+?1?\d{9,15}$'
    return bool(re.match(pattern, phone))


def sanitize_filename(filename: str) -> str:
    """
    Sanitize filename for safe storage
    """
    import re
    # Remove or replace unsafe characters
    filename = re.sub(r'[^\w\s-.]', '', filename)
    filename = re.sub(r'[-\s]+', '-', filename)
    return filename.strip('-')


def generate_upload_path(instance, filename: str) -> str:
    """
    Generate upload path for files
    """
    # Get file extension
    ext = filename.split('.')[-1] if '.' in filename else ''
    
    # Generate unique filename
    unique_filename = f"{uuid.uuid4().hex}.{ext}" if ext else str(uuid.uuid4().hex)
    
    # Create path based on model and date
    model_name = instance.__class__.__name__.lower()
    date_path = timezone.now().strftime('%Y/%m/%d')
    
    return f"{model_name}/{date_path}/{unique_filename}"


def get_client_ip(request) -> str:
    """
    Get client IP address from request
    """
    x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
    if x_forwarded_for:
        ip = x_forwarded_for.split(',')[0]
    else:
        ip = request.META.get('REMOTE_ADDR')
    return ip


def is_valid_uuid(uuid_string: str) -> bool:
    """
    Check if string is a valid UUID
    """
    try:
        uuid.UUID(uuid_string)
        return True
    except ValueError:
        return False


def truncate_text(text: str, max_length: int = 100, suffix: str = "...") -> str:
    """
    Truncate text to specified length
    """
    if len(text) <= max_length:
        return text
    return text[:max_length - len(suffix)] + suffix
