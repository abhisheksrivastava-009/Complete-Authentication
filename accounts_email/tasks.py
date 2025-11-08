from celery import shared_task
from django.core.mail import EmailMultiAlternatives
from django.template.loader import render_to_string
from django.conf import settings

@shared_task
def send_otp_email_task(to_email, subject, context):
    """Render templates and send email. context should include 'code' and 'user_email'."""
    html = render_to_string('accounts_email/otp_email.html', context)
    text = f"Your code is: {context.get('code')}"
    msg = EmailMultiAlternatives(subject, text, settings.DEFAULT_FROM_EMAIL, [to_email])
    msg.attach_alternative(html, "text/html")
    msg.send(fail_silently=False)
