"""
Accounts Tests Package - Test configuration and utilities
"""

# Test configuration
import django
from django.test import TestCase
from django.contrib.auth import get_user_model
from rest_framework.test import APITestCase
from rest_framework_simplejwt.tokens import RefreshToken

User = get_user_model()


class BaseTestCase(TestCase):
    """Base test case with common setup"""
    
    def setUp(self):
        """Set up test data"""
        self.user_data = {
            'username': 'testuser',
            'email': 'test@example.com',
            'password': 'testpass123',
            'first_name': 'Test',
            'last_name': 'User'
        }
        
    def create_user(self, **kwargs):
        """Helper method to create a user"""
        data = self.user_data.copy()
        data.update(kwargs)
        return User.objects.create_user(**data)


class BaseAPITestCase(APITestCase):
    """Base API test case with authentication"""
    
    def setUp(self):
        """Set up test data and authentication"""
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
        
    def authenticate(self, user=None):
        """Authenticate user for API tests"""
        if user is None:
            user = self.user
        refresh = RefreshToken.for_user(user)
        self.client.credentials(HTTP_AUTHORIZATION=f'Bearer {refresh.access_token}')
        return refresh
