from django.core.mail import send_mail
from django.conf import settings
from django.utils import timezone
from mailing.models import Mailing, MailingAttempt

def send_mailing(mailing: Mailing):
    """Sends a mailing to all its recipients."""
    mailing.update_status()
    
    if mailing.status != Mailing.STATUS_RUNNING:
        return False

    recipients = mailing.recipients.all()
    message = mailing.message
    
    for recipient in recipients:
        try:
            send_mail(
                subject=message.subject,
                message=message.body,
                from_email=settings.EMAIL_HOST_USER,
                recipient_list=[recipient.email],
                fail_silently=False,
            )
            MailingAttempt.objects.create(
                status=MailingAttempt.STATUS_SUCCESS,
                server_response='200 OK',
                mailing=mailing
            )
        except Exception as e:
            MailingAttempt.objects.create(
                status=MailingAttempt.STATUS_FAILURE,
                server_response=str(e),
                mailing=mailing
            )
    
    return True
