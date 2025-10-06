"""
Core Exceptions - Custom exception handling for Travelify API
"""
from rest_framework.views import exception_handler
from rest_framework.response import Response
from rest_framework import status
from django.utils.translation import gettext_lazy as _
import logging

logger = logging.getLogger(__name__)


def custom_exception_handler(exc, context):
    """
    Custom exception handler that provides consistent error responses
    """
    # Call REST framework's default exception handler first
    response = exception_handler(exc, context)
    
    if response is not None:
        # Log the exception
        logger.error(f"API Exception: {exc}", exc_info=True)
        
        # Get the view and request from context
        view = context.get('view')
        request = context.get('request')
        
        # Create custom error response
        custom_response_data = {
            'success': False,
            'message': _('An error occurred'),
            'error': {
                'code': response.status_code,
                'details': str(exc),
            },
            'metadata': {
                'timestamp': None,
                'request_id': getattr(request, 'id', None) if request else None,
            }
        }
        
        # Handle different types of errors
        if response.status_code == status.HTTP_400_BAD_REQUEST:
            custom_response_data['message'] = _('Invalid request data')
            if hasattr(response, 'data') and isinstance(response.data, dict):
                custom_response_data['error']['field_errors'] = response.data
        
        elif response.status_code == status.HTTP_401_UNAUTHORIZED:
            custom_response_data['message'] = _('Authentication required')
        
        elif response.status_code == status.HTTP_403_FORBIDDEN:
            custom_response_data['message'] = _('Permission denied')
        
        elif response.status_code == status.HTTP_404_NOT_FOUND:
            custom_response_data['message'] = _('Resource not found')
        
        elif response.status_code == status.HTTP_405_METHOD_NOT_ALLOWED:
            custom_response_data['message'] = _('Method not allowed')
        
        elif response.status_code == status.HTTP_429_TOO_MANY_REQUESTS:
            custom_response_data['message'] = _('Too many requests')
        
        elif response.status_code >= 500:
            custom_response_data['message'] = _('Internal server error')
            # Don't expose internal error details in production
            custom_response_data['error']['details'] = _('An unexpected error occurred')
        
        # Add timestamp
        from django.utils import timezone
        custom_response_data['metadata']['timestamp'] = timezone.now().isoformat()
        
        response.data = custom_response_data
    
    return response


class TravelifyException(Exception):
    """
    Base exception class for Travelify-specific errors
    """
    default_message = _('An error occurred')
    default_code = 'error'
    
    def __init__(self, message=None, code=None):
        self.message = message or self.default_message
        self.code = code or self.default_code
        super().__init__(self.message)


class ValidationException(TravelifyException):
    """
    Custom validation error
    """
    default_message = _('Validation failed')
    default_code = 'validation_error'


class AuthenticationError(TravelifyException):
    """
    Custom authentication error
    """
    default_message = _('Authentication failed')
    default_code = 'authentication_error'


class PermissionError(TravelifyException):
    """
    Custom permission error
    """
    default_message = _('Permission denied')
    default_code = 'permission_error'


class NotFoundException(TravelifyException):
    """
    Custom not found error
    """
    default_message = _('Resource not found')
    default_code = 'not_found'


class BusinessLogicError(TravelifyException):
    """
    Custom business logic error
    """
    default_message = _('Business logic error')
    default_code = 'business_logic_error'


class PaymentException(TravelifyException):
    """
    Custom payment error
    """
    default_message = _('Payment failed')
    default_code = 'payment_error'
