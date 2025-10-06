"""
Core Views - Custom error handlers and utility views
"""
from django.http import JsonResponse
from django.utils.translation import gettext_lazy as _
from rest_framework import status


def handler404(request, exception):
    """
    Custom 404 error handler
    """
    return JsonResponse({
        'success': False,
        'message': _('The requested resource was not found'),
        'error': {
            'code': 404,
            'details': _('Page not found'),
        },
        'metadata': {
            'timestamp': None,
            'path': request.path,
        }
    }, status=status.HTTP_404_NOT_FOUND)


def handler500(request):
    """
    Custom 500 error handler
    """
    return JsonResponse({
        'success': False,
        'message': _('Internal server error'),
        'error': {
            'code': 500,
            'details': _('An unexpected error occurred'),
        },
        'metadata': {
            'timestamp': None,
            'path': request.path,
        }
    }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
