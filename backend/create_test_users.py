#!/usr/bin/env python
"""
Script to create test users in the MongoDB database for local development.
"""
import os
import sys
import django
from datetime import datetime

# Add the backend directory to Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# Load environment variables from .env file
from pathlib import Path
env_file = Path(__file__).parent / '.env'
if env_file.exists():
    with open(env_file) as f:
        for line in f:
            line = line.strip()
            if line and not line.startswith('#') and '=' in line:
                key, value = line.split('=', 1)
                os.environ[key] = value

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'api.settings')
django.setup()

from core.mongo import get_db
from django.contrib.auth.hashers import make_password

def create_test_users():
    """Create test users in MongoDB"""
    db = get_db()
    users_collection = db['users']
    
    # Clear existing users (for clean testing)
    users_collection.delete_many({})
    
    # Test users data
    test_users = [
        {
            'id': 'user-admin-001',
            'employeeId': 'EMP001',
            'firstName': 'Admin',
            'lastName': 'User', 
            'email': 'weintegritywork@gmail.com',
            'phone': '+1234567890',
            'role': 'Admin',
            'department': 'IT',
            'jobTitle': 'System Administrator',
            'dateOfJoining': '2024-01-01',
            'password': make_password('WeInt3grity@bhim'),
            'status': 'active'
        },
    ]
    
    # Insert users
    result = users_collection.insert_many(test_users)
    print(f"✅ Created {len(result.inserted_ids)} test users:")
    
    for user in test_users:
        print(f"   📧 {user['email']} | 🔑 Password: {user['password'].split('$')[-1][:8]}... | 👤 Role: {user['role']}")
    
    print("\n🎯 Login Credentials:")
    print("   Admin:     weintegritywork@gmail.com / WeInt3grity@bhim")
    
    return len(result.inserted_ids)

if __name__ == '__main__':
    try:
        print("🚀 Creating test users in MongoDB...")
        count = create_test_users()
        print(f"\n✅ Successfully created {count} test users!")
        print("🌐 You can now login at: http://localhost:3000")
    except Exception as e:
        print(f"❌ Error creating test users: {e}")
        import traceback
        traceback.print_exc()