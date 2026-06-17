#!/usr/bin/env python
"""
Script to check environment variables for production deployment
"""
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

print("=== Environment Variables Check ===")
print()

# Required environment variables for production
required_vars = {
    'MONGO_URI': 'MongoDB connection string',
    'MONGO_DBNAME': 'MongoDB database name',
    'DJANGO_SECRET_KEY': 'Django secret key for security',
    'DEBUG': 'Debug mode (should be false in production)',
    'ALLOWED_HOSTS': 'Allowed hosts for Django'
}

# Optional environment variables
optional_vars = {
    'USE_MONGOMOCK': 'Use mock database (default: false)',
    'CORS_ALLOWED_ORIGINS': 'CORS allowed origins',
    'EMAIL_HOST': 'Email host for notifications',
    'EMAIL_HOST_USER': 'Email username',
    'EMAIL_HOST_PASSWORD': 'Email password'
}

print("REQUIRED VARIABLES:")
print("-" * 50)
for var, description in required_vars.items():
    value = os.getenv(var)
    status = "✅ SET" if value else "❌ MISSING"
    # Hide sensitive values
    if var in ['DJANGO_SECRET_KEY', 'MONGO_URI'] and value:
        display_value = f"{value[:20]}..." if len(value) > 20 else value
    else:
        display_value = value or "Not set"
    print(f"{var:20} | {status:10} | {display_value}")

print()
print("OPTIONAL VARIABLES:")
print("-" * 50)
for var, description in optional_vars.items():
    value = os.getenv(var)
    status = "✅ SET" if value else "⚠️  DEFAULT"
    display_value = value or "Using default"
    print(f"{var:20} | {status:10} | {display_value}")

print()
print("=== Render Environment Variables Setup ===")
print()
print("Copy these to your Render service environment variables:")
print()

for var in required_vars.keys():
    value = os.getenv(var)
    if value:
        if var == 'MONGO_URI':
            print(f"{var}={value}")
        elif var == 'DJANGO_SECRET_KEY':
            print(f"{var}={value}")
        else:
            print(f"{var}={value}")
    else:
        print(f"{var}=<PLEASE_SET_THIS_VALUE>")

# Add USE_MONGOMOCK explicitly
print(f"USE_MONGOMOCK=false")