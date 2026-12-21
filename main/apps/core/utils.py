from django.conf import settings
from django.core.mail import send_mail, EmailMultiAlternatives


def send_email(subject: str, message: str, to_email: list, html_content=None):
    print(f'\n\n[*] SENDING EMAIL TO {to_email} ....\n')

    from_email = settings.EMAIL_HOST_USER
    if html_content is None:
        send_mail(
            subject,
            message,
            from_email,
            to_email,
            fail_silently=False,
        )
    else:
        email = EmailMultiAlternatives(
            subject, 
            message, 
            from_email,
            to_email
        )
        email.attach_alternative(html_content, "text/html")
        email.send()

    print(f'\n[*] SENDING EMAIL TO {to_email} DONE....\n\n')
