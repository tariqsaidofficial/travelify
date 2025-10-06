"""
Core Response Utilities - Standardized API response helpers
"""
from typing import Any, Dict, Optional, List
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
