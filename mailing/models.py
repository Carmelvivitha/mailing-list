from django.db import models
from django.utils import timezone
from django.conf import settings

NULLABLE = {'null': True, 'blank': True}

class Recipient(models.Model):
    email = models.EmailField(unique=True, verbose_name='Email')
    full_name = models.CharField(max_length=150, verbose_name='Full Name')
    comment = models.TextField(verbose_name='Comment', **NULLABLE)
    owner = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, verbose_name='Owner', **NULLABLE)

    class Meta:
        verbose_name = 'Recipient'
        verbose_name_plural = 'Recipients'

    def __str__(self):
        return f"{self.full_name} ({self.email})"

class Message(models.Model):
    subject = models.CharField(max_length=200, verbose_name='Subject')
    body = models.TextField(verbose_name='Body')
    owner = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, verbose_name='Owner', **NULLABLE)

    class Meta:
        verbose_name = 'Message'
        verbose_name_plural = 'Messages'

    def __str__(self):
        return self.subject

class Mailing(models.Model):
    STATUS_CREATED = 'Создана'
    STATUS_RUNNING = 'Запущена'
    STATUS_COMPLETED = 'Завершена'

    STATUS_CHOICES = [
        (STATUS_CREATED, 'Created'),
        (STATUS_RUNNING, 'Running'),
        (STATUS_COMPLETED, 'Completed'),
    ]

    start_time = models.DateTimeField(verbose_name='Start Time')
    end_time = models.DateTimeField(verbose_name='End Time')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default=STATUS_CREATED, verbose_name='Status')
    
    message = models.ForeignKey(Message, on_delete=models.CASCADE, verbose_name='Message')
    recipients = models.ManyToManyField(Recipient, verbose_name='Recipients')
    
    owner = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, verbose_name='Owner', **NULLABLE)

    def update_status(self):
        now = timezone.now()
        new_status = self.status

        if now < self.start_time:
            new_status = self.STATUS_CREATED
        elif self.start_time <= now <= self.end_time:
            new_status = self.STATUS_RUNNING
        else:
            new_status = self.STATUS_COMPLETED

        if self.status != new_status:
            self.status = new_status
            self.save()

    class Meta:
        verbose_name = 'Mailing'
        verbose_name_plural = 'Mailings'
        permissions = [
            ('can_disable_mailing', 'Can disable mailing'),
            ('can_view_any_mailing', 'Can view any mailing'),
            ('can_view_any_recipient', 'Can view any recipient'),
        ]

    def __str__(self):
        return f"Mailing {self.id} (Status: {self.status})"

class MailingAttempt(models.Model):
    STATUS_SUCCESS = 'Успешно'
    STATUS_FAILURE = 'Не успешно'

    STATUS_CHOICES = [
        (STATUS_SUCCESS, 'Success'),
        (STATUS_FAILURE, 'Failure'),
    ]

    attempt_time = models.DateTimeField(auto_now_add=True, verbose_name='Attempt Time')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, verbose_name='Status')
    server_response = models.TextField(verbose_name='Server Response', **NULLABLE)
    mailing = models.ForeignKey(Mailing, on_delete=models.CASCADE, verbose_name='Mailing')

    class Meta:
        verbose_name = 'Mailing Attempt'
        verbose_name_plural = 'Mailing Attempts'

    def __str__(self):
        return f"Attempt at {self.attempt_time} - {self.status}"
