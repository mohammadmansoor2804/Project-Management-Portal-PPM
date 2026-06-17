#!/usr/bin/env python
import os
import sys
import django

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'api.settings')
django.setup()

from core.mongo import get_db
from django.contrib.auth.hashers import make_password

def reset_admin_password():
    db = get_db()
    
    # Update the admin user password
    new_password = make_password('W3Int3gr1ty14567')
    result = db.users.update_one(
        {'email': 'weintegritywork@gmail.com'},
        {'$set': {'password': new_password}}
    )
    
    print(f'Updated password for weintegritywork@gmail.com: {result.modified_count} user(s)')
    
    if result.modified_count > 0:
        print('✅ Password reset successful!')
        print('Login with: weintegritywork@gmail.com / W3Int3gr1ty14567')
    else:
        print('❌ User not found or password not updated')

if __name__ == '__main__':
    reset_admin_password()