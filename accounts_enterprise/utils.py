# apps/accounts_core/utils.py
import hmac, hashlib, os, secrets
from datetime import timedelta
from django.utils import timezone
from django.conf import settings

from my_auth.accounts_enterprise.models import OTP

OTP_TTL = int(os.getenv('OTP_TTL', '300'))  # 5 minutes

def _hmac_code(code: str, purpose: str, salt: str) -> str:
    key = (settings.SECRET_KEY + purpose + salt).encode()
    return hmac.new(key, code.encode(), hashlib.sha256).hexdigest()

def generate_otp_code(digits=6) -> str:
    # cryptographically secure numeric code
    code = ''.join(str(secrets.randbelow(10)) for _ in range(digits))
    return code

def create_otp(user, purpose, digits=6):
    code = generate_otp_code(digits)
    salt = secrets.token_hex(16)
    code_hash = _hmac_code(code, purpose, salt)
    expires = timezone.now() + timedelta(seconds=OTP_TTL)
    otp = OTP.objects.create(user=user, purpose=purpose, code_hash=f"{salt}${code_hash}", expires_at=expires)
    return otp, code

def verify_otp(user, purpose, code_input):
    # find candidate otps not used and not expired
    candidates = OTP.objects.filter(user=user, purpose=purpose, used=False, expires_at__gt=timezone.now()).order_by('-created_at')[:5]
    for otp in candidates:
        salt, stored_hash = otp.code_hash.split('$',1)
        if hmac.compare_digest(_hmac_code(code_input, purpose, salt), stored_hash):
            return otp
    return None
