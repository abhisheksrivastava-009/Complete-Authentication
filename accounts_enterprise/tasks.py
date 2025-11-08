# accounts_enterprise/tasks.py
from celery import shared_task
from django.template.loader import render_to_string
from django.core.mail import EmailMultiAlternatives
from django.conf import settings


@shared_task
def send_otp_email(subject, to_email, template_name, context):
    html_content = render_to_string(template_name, context)
    text_content = context.get('plain_text', '') or html_content
    msg = EmailMultiAlternatives(subject, text_content, settings.DEFAULT_FROM_EMAIL, [to_email])
    msg.attach_alternative(html_content, "text/html")
    msg.send(fail_silently=False)