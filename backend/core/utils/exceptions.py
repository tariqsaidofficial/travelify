"""
Core Custom Exceptions - Application-specific exception classes
"""
from rest_framework import status
from rest_framework.views import exception_handler
from rest_framework.response import Response
from django.utils.translation import gettext_lazy as _


class CustomAPIException(Exception):
    """
    Base exception class for API errors
    """
    status_code = status.HTTP_400_BAD_REQUEST
    default_detail = _('A server error occurred.')
    default_code = 'error'

    def __init__(self, detail=None, code=None):
        if detail is None:
            detail = self.default_detail
        if code is None:
            code = self.default_code

        self.detail = detail
        self.code = code

    def __str__(self):
        return str(self.detail)


class ValidationException(CustomAPIException):
    """
    Exception raised when validation fails
    """
    status_code = status.HTTP_400_BAD_REQUEST
    default_detail = _('Invalid input data.')
    default_code = 'validation_error'

    def __init__(self, detail=None, field_errors=None):
        super().__init__(detail)
        self.field_errors = field_errors or {}


class NotFoundException(CustomAPIException):
    """
    Exception raised when a resource is not found
    """
    status_code = status.HTTP_404_NOT_FOUND
    default_detail = _('The requested resource was not found.')
    default_code = 'not_found'


class PermissionDeniedException(CustomAPIException):
    """
    Exception raised when permission is denied
    """
    status_code = status.HTTP_403_FORBIDDEN
    default_detail = _('You do not have permission to perform this action.')
    default_code = 'permission_denied'


class AuthenticationException(CustomAPIException):
    """
    Exception raised when authentication fails
    """
    status_code = status.HTTP_401_UNAUTHORIZED
    default_detail = _('Authentication credentials were not provided or are invalid.')
    default_code = 'authentication_failed'


class PaymentException(CustomAPIException):
    """
    Exception raised when payment processing fails
    """
    status_code = status.HTTP_402_PAYMENT_REQUIRED
    default_detail = _('Payment processing failed.')
    default_code = 'payment_failed'


class BookingException(CustomAPIException):
    """
    Exception raised when booking operations fail
    """
    status_code = status.HTTP_409_CONFLICT
    default_detail = _('Booking operation failed.')
    default_code = 'booking_failed'


class RateLimitException(CustomAPIException):
    """
    Exception raised when rate limit is exceeded
    """
    status_code = status.HTTP_429_TOO_MANY_REQUESTS
    default_detail = _('Rate limit exceeded. Please try again later.')
    default_code = 'rate_limit_exceeded'


class ServiceUnavailableException(CustomAPIException):
    """
    Exception raised when service is temporarily unavailable
    """
    status_code = status.HTTP_503_SERVICE_UNAVAILABLE
    default_detail = _('Service temporarily unavailable.')
    default_code = 'service_unavailable'


def custom_exception_handler(exc, context):
    """
    Custom exception handler that returns standardized error responses
    """
    # Call REST framework's default exception handler first
    response = exception_handler(exc, context)

    if response is not None:
        if isinstance(exc, CustomAPIException):
            custom_response_data = {
                'success': False,
                'message': str(exc.detail),
                'code': exc.code,
            }
            
            if hasattr(exc, 'field_errors') and exc.field_errors:
                custom_response_data['errors'] = exc.field_errors
                
            response.data = custom_response_data
        else:
            # Handle other DRF exceptions
            custom_response_data = {
                'success': False,
                'message': 'An error occurred',
            }
            
            if hasattr(response.data, 'get'):
                if 'detail' in response.data:
                    custom_response_data['message'] = str(response.data['detail'])
                elif 'non_field_errors' in response.data:
                    custom_response_data['message'] = str(response.data['non_field_errors'][0])
                
                # Include field-specific errors
                errors = {}
                for field, messages in response.data.items():
                    if field not in ['detail', 'non_field_errors']:
                        errors[field] = messages
                
                if errors:
                    custom_response_data['errors'] = errors
            
            response.data = custom_response_data

    return response
