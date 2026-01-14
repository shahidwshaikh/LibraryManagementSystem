"""
Setup script for Library Management System
Run this script to initialize the database and create a superuser.
"""

import os
import sys
import django

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'library_project.settings')
django.setup()

from django.contrib.auth.models import User
from library_app.models import UserProfile

def create_superuser():
    """Create a superuser if one doesn't exist"""
    if User.objects.filter(is_superuser=True).exists():
        print("Superuser already exists.")
        return
    
    print("Creating superuser...")
    username = input("Enter username (default: admin): ").strip() or "admin"
    email = input("Enter email (default: admin@library.com): ").strip() or "admin@library.com"
    password = input("Enter password: ").strip()
    
    if not password:
        print("Password is required!")
        return
    
    user = User.objects.create_superuser(username=username, email=email, password=password)
    # Create admin profile
    UserProfile.objects.get_or_create(user=user, defaults={'role': 'admin'})
    print(f"Superuser '{username}' created successfully!")

if __name__ == '__main__':
    print("=" * 50)
    print("Library Management System - Setup")
    print("=" * 50)
    print("\nMake sure you have run migrations first:")
    print("  python manage.py makemigrations")
    print("  python manage.py migrate")
    print("\n" + "=" * 50)
    
    response = input("\nDo you want to create a superuser? (y/n): ").strip().lower()
    if response == 'y':
        create_superuser()
    else:
        print("Setup complete. You can create a superuser later using:")
        print("  python manage.py createsuperuser")

