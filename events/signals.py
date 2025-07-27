from django.db.models.signals import m2m_changed
from django.dispatch import receiver
from .models import Event
from django.core.mail import send_mail
from django.conf import settings
from django.contrib.auth.models import User

@receiver(m2m_changed, sender=Event.participants.through)
def send_rsvp_email(sender, instance, action, pk_set, **kwargs):
    if action == 'pre_add':
        # Duplicate RSVP চেক করে রোধ করতে পারো এখানে
        for user_id in pk_set:
            user = User.objects.get(pk=user_id)
            if instance.participants.filter(pk=user.pk).exists():
                pk_set.remove(user_id)  # Duplicate RSVP বাদ দাও

    if action == 'post_add':
        for user_id in pk_set:
            user = User.objects.get(pk=user_id)
            send_mail(
                'RSVP Confirmation',
                f'You have successfully RSVP’d to {instance.name}.',
                settings.DEFAULT_FROM_EMAIL,
                [user.email],
                fail_silently=True,
            )
