from datetime import timezone
from rest_framework import serializers
from django.contrib.auth import authenticate
from .models import User
from .utils import create_otp, verify_otp, mark_otp_used

class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, min_length=8)

    class Meta:
        model = User
        fields = ('email','first_name','last_name','password')

    def create(self, validated_data):
        password = validated_data.pop('password')
        user = User.objects.create_user(**validated_data)
        user.set_password(password)
        user.save()
        otp, code = create_otp(user, 'email_verify')
        # send email in accounts_email via Celery task
        from accounts_email.tasks import send_otp_email_task
        send_otp_email_task.delay(user.email, 'Verify your email', {'code':code, 'user_email': user.email})
        return user

class LoginSerializer(serializers.Serializer):
    email = serializers.EmailField()
    password = serializers.CharField(write_only=True)

    def validate(self, attrs):
        email = attrs.get('email')
        password = attrs.get('password')
        user = authenticate(username=email, password=password)
        if not user:
            raise serializers.ValidationError('Invalid credentials')
        if user.locked_until and user.locked_until > timezone.now():
            raise serializers.ValidationError('Account locked')
        if not user.is_verified:
            raise serializers.ValidationError('Email not verified')
        attrs['user'] = user
        return attrs

class RequestPasswordResetSerializer(serializers.Serializer):
    email = serializers.EmailField()

    def validate_email(self, value):
        if not User.objects.filter(email=value).exists():
            raise serializers.ValidationError('No user with this email')
        return value

    def save(self):
        user = User.objects.get(email=self.validated_data['email'])
        otp, code = create_otp(user, 'password_reset')
        from accounts_email.tasks import send_otp_email_task
        send_otp_email_task.delay(user.email, 'Password reset code', {'code':code, 'user_email': user.email})
        return otp

class ConfirmPasswordResetSerializer(serializers.Serializer):
    email = serializers.EmailField()
    code = serializers.CharField()
    new_password = serializers.CharField(min_length=8)

    def validate(self, attrs):
        try:
            user = User.objects.get(email=attrs['email'])
        except User.DoesNotExist:
            raise serializers.ValidationError('No user with this email')
        otp = verify_otp(user, 'password_reset', attrs['code'])
        if not otp:
            raise serializers.ValidationError('Invalid or expired code')
        attrs['user'] = user
        attrs['otp'] = otp
        return attrs

    def save(self):
        user = self.validated_data['user']
        otp = self.validated_data['otp']
        user.set_password(self.validated_data['new_password'])
        user.save()
        mark_otp_used(otp)
        return user
