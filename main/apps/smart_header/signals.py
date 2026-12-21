import os
from django.conf import settings
from django.db.models.signals import post_save
from django.dispatch import receiver
from django.template import Template, Context

from apps.core.utils import send_email

from .models import Enquiry


@receiver(post_save, sender=Enquiry)
def send_enquiry_mail(sender, instance, created, **kwargs):
    # Load email template
    file_path = os.path.join(settings.BASE_DIR, "templates/emails/enquiry.txt")
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            template_content = file.read()
    except FileNotFoundError:
        template_content = "Dear Team,\n\nWe have received a new enquiry.\n\nBest regards,\nYour Team"

    # Render template with context data
    template = Template(template_content)
    context = Context({
        "sender_name": instance.name,
        "sender_email": instance.email,
        "sender_phone": instance.phone,
        "sender_message": instance.message,
    })
    message = template.render(context)

    if created:
        # Send Enquiry Email
        send_email(
            subject=f'New Enquiry from {instance.name}',
            message=message,
            to_email=[settings.EMAIL_DEFAULT_USER],
        )
