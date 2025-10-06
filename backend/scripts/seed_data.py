#!/usr/bin/env python
"""
Seed Data Script for Travelify Backend - Create sample data for development
"""
import os
import sys
import django
import random
from decimal import Decimal
from datetime import datetime, timedelta
from django.utils import timezone

# Add the project directory to Python path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'travelify.settings.development')
django.setup()

from django.contrib.auth import get_user_model
from apps.hotels.models import Hotel, RoomType, HotelAmenity, Availability
from apps.bookings.models import Booking
from apps.commerce.models import Product, Category
from apps.loyalty.models import LoyaltyTier

User = get_user_model()

# Sample data
CITIES = ['الرياض', 'جدة', 'الدمام', 'مكة المكرمة', 'المدينة المنورة', 'الطائف']
HOTEL_NAMES = ['فندق الفيصلية', 'فندق الريتز كارلتون', 'فندق هيلتون', 'فندق شيراتون']
AMENITIES = ['واي فاي مجاني', 'مسبح', 'صالة رياضية', 'سبا', 'مطعم', 'موقف سيارات']


def create_users(count=20):
    """Create sample users"""
    print(f"🔄 Creating {count} sample users...")
    
    users_created = 0
    for i in range(count):
        try:
            email = f"user{i+1}@example.com"
            if not User.objects.filter(email=email).exists():
                user = User.objects.create_user(
                    username=f"user{i+1}",
                    email=email,
                    password="password123",
                    first_name=f"User{i+1}",
                    last_name="Test",
                    phone_number=f"+966{random.randint(500000000, 599999999)}",
                    loyalty_points=random.randint(0, 500)
                )
                users_created += 1
        except Exception as e:
            print(f"Error creating user {i+1}: {e}")
    
    print(f"✅ Created {users_created} users")
    return users_created


def create_hotel_owners(count=5):
    """Create sample hotel owners"""
    print(f"🔄 Creating {count} hotel owners...")
    
    owners_created = 0
    for i in range(count):
        try:
            email = f"owner{i+1}@example.com"
            if not User.objects.filter(email=email).exists():
                owner = User.objects.create_user(
                    username=f"owner{i+1}",
                    email=email,
                    password="password123",
                    first_name=f"Owner{i+1}",
                    last_name="Hotel",
                    phone_number=f"+966{random.randint(500000000, 599999999)}",
                    user_type=User.UserType.HOTEL_OWNER,
                    is_verified=True
                )
                owners_created += 1
        except Exception as e:
            print(f"Error creating owner {i+1}: {e}")
    
    print(f"✅ Created {owners_created} hotel owners")
    return owners_created


def create_amenities():
    """Create hotel amenities"""
    print("🔄 Creating hotel amenities...")
    
    amenities_created = 0
    for amenity_name in AMENITIES:
        try:
            amenity, created = HotelAmenity.objects.get_or_create(
                name=amenity_name,
                defaults={'description': f'وصف {amenity_name}'}
            )
            if created:
                amenities_created += 1
        except Exception as e:
            print(f"Error creating amenity {amenity_name}: {e}")
    
    print(f"✅ Created {amenities_created} amenities")
    return amenities_created


def create_hotels(count=10):
    """Create sample hotels"""
    print(f"🔄 Creating {count} sample hotels...")
    
    owners = list(User.objects.filter(user_type=User.UserType.HOTEL_OWNER))
    amenities = list(HotelAmenity.objects.all())
    
    hotels_created = 0
    for i in range(count):
        try:
            hotel = Hotel.objects.create(
                name=f"{random.choice(HOTEL_NAMES)} {i+1}",
                description=f"فندق رائع في {random.choice(CITIES)}",
                address=f"شارع الملك فهد، {random.choice(CITIES)}",
                city=random.choice(CITIES),
                country="المملكة العربية السعودية",
                latitude=Decimal(str(random.uniform(20.0, 32.0))),
                longitude=Decimal(str(random.uniform(36.0, 50.0))),
                star_rating=random.randint(3, 5),
                owner=random.choice(owners) if owners else None,
                is_active=True
            )
            
            # Add random amenities
            if amenities:
                hotel_amenities = random.sample(amenities, random.randint(2, 4))
                hotel.amenities.set(hotel_amenities)
            
            hotels_created += 1
        except Exception as e:
            print(f"Error creating hotel {i+1}: {e}")
    
    print(f"✅ Created {hotels_created} hotels")
    return hotels_created


def main():
    """Main function to create all sample data"""
    print("🚀 Starting Travelify Sample Data Creation...")
    print("=" * 50)
    
    try:
        # Create users
        create_users(20)
        create_hotel_owners(5)
        
        # Create hotel-related data
        create_amenities()
        create_hotels(10)
        
        print("=" * 50)
        print("🎉 Sample data creation completed successfully!")
        print(f"👥 Total Users: {User.objects.count()}")
        print(f"🏨 Total Hotels: {Hotel.objects.count()}")
        
    except Exception as e:
        print(f"❌ Error during sample data creation: {e}")
        sys.exit(1)


if __name__ == '__main__':
    main()
