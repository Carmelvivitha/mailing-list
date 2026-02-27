from django.core.management.base import BaseCommand
from mailing.models import Mailing
from mailing.services import send_mailing

class Command(BaseCommand):
    help = 'Sends all active mailings'

    def handle(self, *args, **options):
        active_mailings = Mailing.objects.filter(status=Mailing.STATUS_RUNNING)
        for mailing in active_mailings:
            self.stdout.write(f'Sending mailing {mailing.id}...')
            send_mailing(mailing)
        self.stdout.write(self.style.SUCCESS('Finished sending active mailings'))
