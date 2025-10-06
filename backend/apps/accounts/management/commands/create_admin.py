"""
Management command to create admin user
"""
from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model

User = get_user_model()


class Command(BaseCommand):
    help = 'Create admin user'

    def add_arguments(self, parser):
        parser.add_argument('--username', type=str, default='admin')
        parser.add_argument('--email', type=str, default='admin@travelify.com')
        parser.add_argument('--password', type=str, default='admin123')

    def handle(self, *args, **options):
        username = options['username']
        email = options['email']
        password = options['password']

        if User.objects.filter(username=username).exists():
            self.stdout.write(
                self.style.WARNING(f'User "{username}" already exists')
            )
            return

        user = User.objects.create_superuser(
            username=username,
            email=email,
            password=password,
            first_name='Admin',
            last_name='User',
            role=User.Role.SUPER_ADMIN
        )

        self.stdout.write(
            self.style.SUCCESS(
                f'Successfully created admin user "{username}" with email "{email}"'
            )
        )
        self.stdout.write(
            self.style.WARNING(
                f'Default password is "{password}" - please change it immediately!'
            )
        )
