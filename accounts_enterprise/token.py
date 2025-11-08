# apps/accounts_core/tokens.py
import hmac, hashlib
import os
from django.conf import settings
from datetime import timedelta
from django.utils import timezone
import secrets

from my_auth.accounts_enterprise.models import RefreshToken

REFRESH_TTL_DAYS = int(os.getenv('REFRESH_TTL_DAYS','30'))

def _hash_token(token):
    return hmac.new(settings.SECRET_KEY.encode(), token.encode(), hashlib.sha256).hexdigest()

def create_refresh_token(device):
    token = secrets.token_urlsafe(64)
    expires = timezone.now() + timedelta(days=REFRESH_TTL_DAYS)
    RefreshToken.objects.create(device=device, token_hash=_hash_token(token), expires_at=expires)
    return token
