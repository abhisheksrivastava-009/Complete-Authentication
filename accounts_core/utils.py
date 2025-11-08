import hmac, hashlib, secrets
from django.conf import settings
from django.utils import timezone
from datetime import timedelta
from .models import OTP, RefreshToken, DeviceSession

OTP_TTL_SECONDS = 300
REFRESH_TTL_DAYS = 30

def _hmac(value: str, salt: str) -> str:
    key = (settings.SECRET_KEY + salt).encode()
    return hmac.new(key, value.encode(), hashlib.sha256).hexdigest()

def generate_otp_code(digits=6) -> str:
    return ''.join(str(secrets.randbelow(10)) for _ in range(digits))

def create_otp(user, purpose, digits=6):
    code = generate_otp_code(digits)
    salt = secrets.token_hex(8)
    code_hash = _hmac(code, salt)
    expires = timezone.now() + timedelta(seconds=OTP_TTL_SECONDS)
    otp = OTP.objects.create(user=user, purpose=purpose, code_hash=f"{salt}${code_hash}", expires_at=expires)
    return otp, code

def verify_otp(user, purpose, code_input):
    candidates = OTP.objects.filter(user=user, purpose=purpose, used=False, expires_at__gt=timezone.now()).order_by('-created_at')
    for otp in candidates:
        try:
            salt, stored = otp.code_hash.split('$',1)
        except ValueError:
            continue
        if hmac.compare_digest(_hmac(code_input, salt), stored):
            return otp
    return None

def mark_otp_used(otp: OTP):
    otp.used = True
    otp.save(update_fields=['used'])

# Refresh token helpers
def _hash_refresh_token(token: str) -> str:
    return _hmac(token, 'refresh')

def create_refresh_token_for_device(device: DeviceSession):
    token = secrets.token_urlsafe(64)
    token_hash = _hash_refresh_token(token)
    expires = timezone.now() + timedelta(days=REFRESH_TTL_DAYS)
    rt = RefreshToken.objects.create(device=device, token_hash=token_hash, expires_at=expires)
    return rt, token

def find_refresh_token(token: str):
    token_hash = _hash_refresh_token(token)
    try:
        return RefreshToken.objects.get(token_hash=token_hash)
    except RefreshToken.DoesNotExist:
        return None
