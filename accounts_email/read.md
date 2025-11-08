DJANGO_SECRET_KEY=django-insecure-*gg=r&6k@6rk33@ft%q@m_w3g$7mxs8bxeu+r!nv^9o5bhxez_
DJANGO_DEBUG=True
DJANGO_ALLOWED_HOSTS=localhost,127.0.0.1

POSTGRES_DB=django_auth
POSTGRES_USER=postgres
POSTGRES_PASSWORD=Centman7089$
POSTGRES_HOST=localhost
POSTGRES_PORT=5432
ENGINE=django.db.backends.postgresql
# postgresql://neondb_owner:****************@ep-round-moon-adecjbvs-pooler.c-2.us-east-1.aws.neon.tech/django_auth?sslmode=require&channel_binding=require
# postgresql://neondb_owner:****************@ep-round-moon-adecjbvs-pooler.c-2.us-east-1.aws.neon.tech/django_auth?sslmode=require&channel_binding=require

# DATABASE_URL='postgresql://neondb_owner:npg_RlxT1bXfaQL3@ep-round-moon-adecjbvs-pooler.c-2.us-east-1.aws.neon.tech/django_auth?sslmode=require&channel_binding=require'
DATABASE_URL=postgresql://django_auth_z6l4_user:orruzoZMP9rnZCkwsdZlAj5jEBZQjt7V@dpg-d2va8j15pdvs73b772hg-a.oregon-postgres.render.com/django_auth_z6l4

# DATABASES = {
#     'default': {
#         'ENGINE': 'django.db.backends.postgresql',
#         'NAME': 'auth_app',
#         'USER': 'postgres',
#         'PASSWORD': 'Centman7089$',
#         'HOST': 'localhost',
#         'PORT': '5432'
#     }
# }

# REDIS_URL=redis://redis:6379/0

# EMAIL_HOST=smtp.sendgrid.net
# EMAIL_PORT=587
# EMAIL_HOST_USER=apikey
# EMAIL_HOST_PASSWORD=SENDGRID_API_KEY
# DEFAULT_FROM_EMAIL=no-reply@example.com

# PAYSTACK_SECRET_KEY=sk_test_1179825fbfadc0d51429788c3f6d1e6e2f42d290
# PAYSTACK_WEBHOOK_SECRET=pk_test_3883cef16ef090b06ed14f84afbe583c9850f9de

PAYSTACK_PUBLIC_KEY=pk_test_3883cef16ef090b06ed14f84afbe583c9850f9de
PAYSTACK_SECRET_KEY=sk_test_1179825fbfadc0d51429788c3f6d1e6e2f42d290
# PAYSTACK_WEBHOOK_SECRET=whsec_xxxxxxxxxxxxxxxxxxxx




SIMPLE_JWT_SECRET_KEY=cbvbvhfnfjfnvhvn7u4859900dmfv
SITE_DOMAIN=localhost:8000

# Celery
CELERY_BROKER_URL=redis://127.0.0.1:6379/0
CELERY_RESULT_BACKEND=redis://127.0.0.1:6379/0
REDIS_URL=redis://127.0.0.1:6379/1

# Email
EMAIL_HOST_USER=oghaleinnocent93@gmail.com
EMAIL_HOST_PASSWORD=dfkaozufivbjwcps

# # Optional: use Redis for caching
# CACHES = {
#     "default": {
#         "BACKEND": "django_redis.cache.RedisCache",
#         "LOCATION": "redis://127.0.0.1:6379/1",
#         "OPTIONS": {
#             "CLIENT_CLASS": "django_redis.client.DefaultClient",
#         }
#     }
# }

