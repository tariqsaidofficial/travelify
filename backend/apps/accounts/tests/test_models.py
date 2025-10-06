"""
Accounts Models Tests
"""
from django.test import TestCase
from django.contrib.auth import get_user_model
from django.core.exceptions import ValidationError
from django.db import IntegrityError
from . import BaseTestCase

User = get_user_model()


class TestUserModel(BaseTestCase):
    """Test User model functionality"""
    
    def test_create_user(self):
        """Test creating a regular user"""
        user = self.create_user()
        
        self.assertEqual(user.username, 'testuser')
        self.assertEqual(user.email, 'test@example.com')
        self.assertTrue(user.check_password('testpass123'))
        self.assertFalse(user.is_staff)
        self.assertFalse(user.is_superuser)
        self.assertEqual(user.user_type, User.UserType.REGULAR)
    
    def test_create_superuser(self):
        """Test creating a superuser"""
        user = User.objects.create_superuser(
            username='admin',
            email='admin@example.com',
            password='adminpass123'
        )
        
        self.assertTrue(user.is_staff)
        self.assertTrue(user.is_superuser)
        self.assertEqual(user.user_type, User.UserType.ADMIN)
    
    def test_user_string_representation(self):
        """Test user string representation"""
        user = self.create_user()
        self.assertEqual(str(user), 'testuser')
    
    def test_user_full_name(self):
        """Test user full name property"""
        user = self.create_user()
        self.assertEqual(user.full_name, 'Test User')
    
    def test_unique_email(self):
        """Test that email must be unique"""
        self.create_user()
        
        with self.assertRaises(IntegrityError):
            User.objects.create_user(
                username='testuser2',
                email='test@example.com',  # Same email
                password='testpass123'
            )
    
    def test_user_types(self):
        """Test different user types"""
        # Regular user
        regular_user = self.create_user()
        self.assertEqual(regular_user.user_type, User.UserType.REGULAR)
        
        # Hotel owner
        hotel_owner = self.create_user(
            username='hotelowner',
            email='owner@example.com',
            user_type=User.UserType.HOTEL_OWNER
        )
        self.assertEqual(hotel_owner.user_type, User.UserType.HOTEL_OWNER)
        
        # Seller
        seller = self.create_user(
            username='seller',
            email='seller@example.com',
            user_type=User.UserType.SELLER
        )
        self.assertEqual(seller.user_type, User.UserType.SELLER)
    
    def test_loyalty_points(self):
        """Test loyalty points functionality"""
        user = self.create_user()
        
        # Default loyalty points
        self.assertEqual(user.loyalty_points, 0)
        
        # Add loyalty points
        user.loyalty_points = 100
        user.save()
        
        user.refresh_from_db()
        self.assertEqual(user.loyalty_points, 100)
    
    def test_user_verification(self):
        """Test user verification status"""
        user = self.create_user()
        
        # Default verification status
        self.assertFalse(user.is_verified)
        
        # Verify user
        user.is_verified = True
        user.save()
        
        user.refresh_from_db()
        self.assertTrue(user.is_verified)
