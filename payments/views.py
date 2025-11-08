from django.shortcuts import render

# Create your views here.
from django.views.decorators.csrf import csrf_exempt
from django.http import HttpResponse, JsonResponse
from django.conf import settings
import hmac, hashlib, json
from .models import PaymentEvent
from .tasks import process_paystack_event

@csrf_exempt
def paystack_webhook(request):
    signature = request.META.get('HTTP_X_PAYSTACK_SIGNATURE')
    payload = request.body
    if signature is None:
        return HttpResponse(status=400)
    computed = hmac.new(settings.PAYSTACK_WEBHOOK_SECRET.encode(), payload, hashlib.sha512).hexdigest()
    if not hmac.compare_digest(computed, signature):
        return HttpResponse(status=400)
    data = json.loads(payload)
    ev = PaymentEvent.objects.create(provider='paystack', event_type=data.get('event','unknown'), raw_payload=data)
    process_paystack_event.delay(str(ev.id))
    return JsonResponse({'status':'ok'})
