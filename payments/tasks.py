from celery import shared_task
from .models import PaymentEvent

@shared_task
def process_paystack_event(event_id):
    try:
        ev = PaymentEvent.objects.get(id=event_id)
    except PaymentEvent.DoesNotExist:
        return
    if ev.processed:
        return
    # TODO: add domain-specific processing here (orders, credits, invoices)
    ev.processed = True
    ev.save()
