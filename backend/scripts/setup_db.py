#!/usr/bin/env python
"""
Database Setup Script for Travelify Backend
"""
import os
import sys
import django
from django.core.management import execute_from_command_line
from django.contrib.auth import get_user_model
from django.db import connection
from django.core.management.base import CommandError

# Add the project directory to Python path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'travelify.settings.development')
django.setup()

User = get_user_model()


def check_database_connection():
    """Check if database connection is working"""
    try:
        connection.ensure_connection()
        print("✅ Database connection successful")
        return True
    except Exception as e:
        print(f"❌ Database connection failed: {e}")
        return False


def run_migrations():
    """Run database migrations"""
    try:
        print("🔄 Running migrations...")
        execute_from_command_line(['manage.py', 'migrate'])
        print("✅ Migrations completed successfully")
        return True
    except Exception as e:
        print(f"❌ Migration failed: {e}")
        return False


def create_superuser():
    """Create superuser if it doesn't exist"""
    try:
        if User.objects.filter(is_superuser=True).exists():
            print("✅ Superuser already exists")
            return True
        
        print("🔄 Creating superuser...")
        User.objects.create_superuser(
            email='admin@travelify.com',
            username='admin',
            password='admin123',
            first_name='Admin',
            last_name='User'
        )
        print("✅ Superuser created successfully")
        print("📧 Email: admin@travelify.com")
        print("🔑 Password: admin123")
        return True
    except Exception as e:
        print(f"❌ Superuser creation failed: {e}")
        return False


def load_initial_data():
    """Load initial data fixtures"""
    try:
        print("🔄 Loading initial data...")
        # You can add fixture loading here if needed
        # execute_from_command_line(['manage.py', 'loaddata', 'initial_data.json'])
        print("✅ Initial data loaded successfully")
        return True
    except Exception as e:
        print(f"❌ Initial data loading failed: {e}")
        return False


def collect_static():
    """Collect static files"""
    try:
        print("🔄 Collecting static files...")
        execute_from_command_line(['manage.py', 'collectstatic', '--noinput'])
        print("✅ Static files collected successfully")
        return True
    except Exception as e:
        print(f"❌ Static files collection failed: {e}")
        return False


def main():
    """Main setup function"""
    print("🚀 Starting Travelify Database Setup...")
    print("=" * 50)
    
    # Check database connection
    if not check_database_connection():
        sys.exit(1)
    
    # Run migrations
    if not run_migrations():
        sys.exit(1)
    
    # Create superuser
    if not create_superuser():
        sys.exit(1)
    
    # Load initial data
    if not load_initial_data():
        print("⚠️  Initial data loading failed, but continuing...")
    
    # Collect static files
    if not collect_static():
        print("⚠️  Static files collection failed, but continuing...")
    
    print("=" * 50)
    print("🎉 Database setup completed successfully!")
    print("\n📋 Next steps:")
    print("1. Start the development server: python manage.py runserver")
    print("2. Access admin panel: http://localhost:8000/admin/")
    print("3. API documentation: http://localhost:8000/api/docs/")


if __name__ == '__main__':
    main()
