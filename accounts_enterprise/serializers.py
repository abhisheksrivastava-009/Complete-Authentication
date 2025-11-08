# accounts_enterprise/serializers.py
from rest_framework import serializers
from django.contrib.auth import authenticate
from django.utils import timezone
from .models import User, OTP
from .utils import create_otp_for_user, mark_otp_used
from .tasks import send_otp_email
from datetime import timedelta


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
        otp = create_otp_for_user(user, 'verification')
        context = {'code': otp.code, 'user': user, 'plain_text': f'Your verification code is {otp.code}'}
        send_otp_email.delay('Verify your email', user.email, 'accounts_enterprise/emails/verification.html', context)
        return user




class LoginSerializer(serializers.Serializer):
    email = serializers.EmailField()
    password = serializers.CharField(write_only=True)


    def validate(self, attrs):
        email = attrs.get('email')
        password = attrs.get('password')
        try:
            user = User.objects.get(email=email)
        except User.DoesNotExist:
            raise serializers.ValidationError('Invalid credentials')


        # check locked
        if user.locked_until and user.locked_until > timezone.now():
            raise serializers.ValidationError('Account locked. Try again later.')


        user_obj = authenticate(username=email, password=password)
        if not user_obj:
        # increment failed attempts
            user.failed_login_attempts += 1
            if user.failed_login_attempts >= 5:
                user.locked_until = timezone.now() + timedelta(minutes=15)
                user.failed_login_attempts = 0
            user.save(update_fields=['failed_login_attempts','locked_until'])
            raise serializers.ValidationError('Invalid credentials')


        # reset failed attempts
        user.failed_login_attempts = 0
        user.locked_until = None
        user.save(update_fields=['failed_login_attempts','locked_until'])


        if not user.is_verified:
            raise serializers.ValidationError('Email not verified')


        attrs['user'] = user
        return attrs
        
    
class RequestOTPSerializer(serializers.Serializer):
    email = serializers.EmailField()
    purpose = serializers.ChoiceField(choices=['verification','password_reset'])


    def validate_email(self, value):
        if not User.objects.filter(email=value).exists():
            raise serializers.ValidationError('No user with this email')
        return value


    def save(self):
        user = User.objects.get(email=self.validated_data['email'])
        otp = create_otp_for_user(user, self.validated_data['purpose'])
        template = 'accounts_enterprise/emails/verification.html' if self.validated_data['purpose']=='verification' else 'accounts_enterprise/emails/password_reset.html'
        context = {'code': otp.code, 'user': user, 'plain_text': f'Your code is {otp.code}'}
        send_otp_email.delay('Your code', user.email, template, context)
        return otp
    
class ConfirmOTPSerializer(serializers.Serializer):
    email = serializers.EmailField()
    code = serializers.CharField()
    purpose = serializers.ChoiceField(choices=['verification','password_reset'])
    new_password = serializers.CharField(write_only=True, required=False)


    def validate(self, attrs):
        try:
            user = User.objects.get(email=attrs['email'])
        except User.DoesNotExist:
            raise serializers.ValidationError('No user with this email')


        otp_qs = OTP.objects.filter(user=user, purpose=attrs['purpose'], code=attrs['code'], used=False).order_by('-created_at')
        if not otp_qs.exists():
            raise serializers.ValidationError('Invalid or expired code')
        otp = otp_qs.first()
        if not otp.is_valid():
            raise serializers.ValidationError('Code expired')
        attrs['user'] = user
        attrs['otp'] = otp
        return attrs


    def save(self):
        user = self.validated_data['user']
        otp = self.validated_data['otp']
        purpose = self.validated_data['purpose']
        if purpose == 'verification':
            user.is_verified = True
            user.save(update_fields=['is_verified'])
        elif purpose == 'password_reset':
            user.set_password(self.validated_data['new_password'])
            user.save()
        mark_otp_used(otp)
        return user