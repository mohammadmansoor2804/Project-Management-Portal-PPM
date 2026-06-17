from django.core.management.base import BaseCommand
from django.contrib.auth.hashers import make_password
from core.mongo import get_db


class Command(BaseCommand):
    help = 'Create test users for local development'

    def handle(self, *args, **options):
        self.stdout.write('🚀 Creating test users in MongoDB...')
        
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
                'email': 'admin@weintegrity.com',
                'phone': '+1234567890',
                'role': 'Admin',
                'department': 'IT',
                'jobTitle': 'System Administrator',
                'dateOfJoining': '2024-01-01',
                'password': make_password('admin123'),
                'status': 'active'
            },
            {
                'id': 'user-po-001',
                'employeeId': 'EMP002',
                'firstName': 'Product',
                'lastName': 'Owner',
                'email': 'po@weintegrity.com',
                'phone': '+1234567891',
                'role': 'Product Owner',
                'department': 'Product',
                'jobTitle': 'Senior Product Owner',
                'dateOfJoining': '2024-01-15',
                'password': make_password('po123'),
                'status': 'active'
            },
            {
                'id': 'user-dev-001',
                'employeeId': 'EMP003',
                'firstName': 'John',
                'lastName': 'Developer',
                'email': 'john@weintegrity.com',
                'phone': '+1234567892',
                'role': 'Developer',
                'department': 'Engineering',
                'jobTitle': 'Senior Software Developer',
                'dateOfJoining': '2024-02-01',
                'password': make_password('dev123'),
                'status': 'active'
            },
            {
                'id': 'user-tester-001',
                'employeeId': 'EMP004',
                'firstName': 'Jane',
                'lastName': 'Tester',
                'email': 'jane@weintegrity.com',
                'phone': '+1234567893',
                'role': 'Tester',
                'department': 'QA',
                'jobTitle': 'QA Engineer',
                'dateOfJoining': '2024-02-15',
                'password': make_password('test123'),
                'status': 'active'
            },
            {
                'id': 'user-manager-001',
                'employeeId': 'EMP005',
                'firstName': 'Mike',
                'lastName': 'Manager',
                'email': 'mike@weintegrity.com',
                'phone': '+1234567894',
                'role': 'Manager',
                'department': 'Management',
                'jobTitle': 'Project Manager',
                'dateOfJoining': '2024-01-10',
                'password': make_password('manager123'),
                'status': 'active'
            }
        ]
        
        # Insert users
        result = users_collection.insert_many(test_users)
        
        self.stdout.write(
            self.style.SUCCESS(f'✅ Created {len(result.inserted_ids)} test users!')
        )
        
        self.stdout.write('\n🎯 Login Credentials:')
        self.stdout.write('   Admin:     admin@weintegrity.com / admin123')
        self.stdout.write('   PO:        po@weintegrity.com / po123')
        self.stdout.write('   Developer: john@weintegrity.com / dev123')
        self.stdout.write('   Tester:    jane@weintegrity.com / test123')
        self.stdout.write('   Manager:   mike@weintegrity.com / manager123')
        self.stdout.write('\n🌐 You can now login at: http://localhost:3000')