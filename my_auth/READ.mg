# Django Enterprise Auth (Paystack) - Skeleton


This project is a secure, production-oriented Django REST backend implementing:
- Custom user model (UUID primary key, Argon2 password hashing)
- DB-backed OTP (single-use, hashed)
- Device sessions and opaque refresh tokens (token hash stored)
- Short JWT access tokens + opaque refresh tokens with rotation
- Celery + Redis for async email and webhook processing
- Rate-limiting stubs (Redis-based)
- Paystack webhook endpoint with signature verification, idempotency
- Tests (pytest)


## Quick start (Docker)
1. Copy `.env.example` to `.env` and fill values.
2. `docker-compose up --build -d`
3. `docker-compose exec web python manage.py migrate`
4. `docker-compose exec web python manage.py createsuperuser`
5. API served at `http://localhost:8000`


---


Sensitive values must be stored in environment variables. This skeleton is intentionally opinionated for security — review and adapt for your environment.