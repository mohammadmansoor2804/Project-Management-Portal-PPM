from django.core.management.base import BaseCommand
from django.contrib.auth.hashers import make_password
from core.mongo import get_db


class Command(BaseCommand):
    help = 'Reset admin password in MongoDB'

    def add_arguments(self, parser):
        parser.add_argument(
            '--password',
            type=str,
            default='W3Int3gr1ty14567',
            help='New password for admin user'
        )

    def handle(self, *args, **options):
        password = options['password']
        
        try:
            db = get_db()
            
            # Update the admin user password
            new_password = make_password(password)
            result = db.users.update_one(
                {'email': 'weintegritywork@gmail.com'},
                {'$set': {'password': new_password}}
            )
            
            if result.modified_count > 0:
                self.stdout.write(
                    self.style.SUCCESS(
                        f'✅ Successfully updated password for weintegritywork@gmail.com'
                    )
                )
                self.stdout.write(f'New password: {password}')
            else:
                self.stdout.write(
                    self.style.ERROR('❌ User not found or password not updated')
                )
                
        except Exception as e:
            self.stdout.write(
                self.style.ERROR(f'❌ Error updating password: {e}')
            )