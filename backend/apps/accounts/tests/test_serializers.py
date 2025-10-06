"""
Accounts Serializers Tests
"""
from django.test import TestCase
from django.contrib.auth import get_user_model
from rest_framework.test import APITestCase
from apps.accounts.serializers import (
    UserRegistrationSerializer,
    UserSerializer,
    UserProfileSerializer,
    PasswordChangeSerializer
)
from . import BaseTestCase

User = get_user_model()


class TestUserRegistrationSerializer(BaseTestCase):
    """Test UserRegistrationSerializer"""
    
    def test_valid_registration_data(self):
        """Test serializer with valid registration data"""
        data = {
            'username': 'newuser',
            'email': 'newuser@example.com',
            'password': 'newpass123',
            'password_confirm': 'newpass123',
            'first_name': 'New',
            'last_name': 'User'
        }
        
        serializer = UserRegistrationSerializer(data=data)
        self.assertTrue(serializer.is_valid())
        
        user = serializer.save()
        self.assertEqual(user.username, 'newuser')
        self.assertEqual(user.email, 'newuser@example.com')
        self.assertTrue(user.check_password('newpass123'))
    
    def test_password_mismatch(self):
        """Test serializer with mismatched passwords"""
        data = {
            'username': 'newuser',
            'email': 'newuser@example.com',
            'password': 'newpass123',
            'password_confirm': 'differentpass',
            'first_name': 'New',
            'last_name': 'User'
        }
        
        serializer = UserRegistrationSerializer(data=data)
        self.assertFalse(serializer.is_valid())


class TestUserSerializer(BaseTestCase):
    """Test UserSerializer"""
    
    def test_user_serialization(self):
        """Test user serialization"""
        user = self.create_user()
        serializer = UserSerializer(user)
        
        data = serializer.data
        self.assertEqual(data['username'], 'testuser')
        self.assertEqual(data['email'], 'test@example.com')
        self.assertNotIn('password', data)  # Password should not be serialized
