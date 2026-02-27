from django.core.management.base import BaseCommand
from django.contrib.auth.models import Group, Permission
from django.contrib.contenttypes.models import ContentType
from mailing.models import Mailing, Recipient, Message

class Command(BaseCommand):
    help = 'Creates the Managers group and assigns required permissions'

    def handle(self, *args, **options):
        group, created = Group.objects.get_or_create(name='Managers')
        
        # Permissions as per specification
        permissions = [
            'can_disable_mailing',
            'can_view_any_mailing',
            'can_view_any_recipient',
        ]
        
        mailing_content_type = ContentType.objects.get_for_model(Mailing)
        
        for perm_code in permissions:
            permission = Permission.objects.filter(codename=perm_code, content_type=mailing_content_type).first()
            if permission:
                group.permissions.add(permission)
                self.stdout.write(f'Added permission {perm_code} to Managers group')
            else:
                self.stdout.write(self.style.WARNING(f'Permission {perm_code} not found!'))

        self.stdout.write(self.style.SUCCESS('Successfully configured Managers group'))
