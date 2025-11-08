from rest_framework import generics, status, permissions
from rest_framework.response import Response
from rest_framework_simplejwt.tokens import AccessToken
from rest_framework_simplejwt.views import TokenObtainPairView
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
from django.utils import timezone
from .serializers import (RegisterSerializer, LoginSerializer, RequestPasswordResetSerializer, ConfirmPasswordResetSerializer)
from .models import DeviceSession, RefreshToken
from .utils import create_refresh_token_for_device, find_refresh_token
from rest_framework.views import APIView

class RegisterAPIView(generics.CreateAPIView):
    serializer_class = RegisterSerializer

class CustomTokenObtainPairSerializer(TokenObtainPairSerializer):
    @classmethod
    def get_token(cls, user):
        token = super().get_token(user)
        token['email'] = user.email
        token['is_verified'] = user.is_verified
        return token

class LoginAPIView(generics.GenericAPIView):
    serializer_class = LoginSerializer

    def post(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.validated_data['user']
        ua = request.META.get('HTTP_USER_AGENT','')[:512]
        ip = request.META.get('REMOTE_ADDR')
        device = DeviceSession.objects.create(user=user, user_agent=ua, ip=ip)
        rt_obj, rt = create_refresh_token_for_device(device)
        access = AccessToken.for_user(user)
        return Response({'access': str(access), 'refresh': rt}, status=200)

class RefreshAPIView(APIView):
    permission_classes = (permissions.AllowAny,)

    def post(self, request):
        refresh_token = request.data.get('refresh')
        if not refresh_token:
            return Response({'detail':'refresh token required'}, status=400)
        rt_obj = find_refresh_token(refresh_token)
        if not rt_obj or rt_obj.revoked_at or rt_obj.expires_at < timezone.now():
            return Response({'detail':'invalid or expired refresh token'}, status=400)
        rt_obj.revoked_at = timezone.now()
        rt_obj.save()
        new_rt_obj, new_token = create_refresh_token_for_device(rt_obj.device)
        access = AccessToken.for_user(rt_obj.device.user)
        return Response({'access':str(access), 'refresh':new_token}, status=200)

class RequestPasswordResetView(generics.GenericAPIView):
    serializer_class = RequestPasswordResetSerializer

    def post(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response({'detail':'OTP sent if email exists'}, status=200)

class ConfirmPasswordResetView(generics.GenericAPIView):
    serializer_class = ConfirmPasswordResetSerializer

    def post(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()
        RefreshToken.objects.filter(device__user=user, revoked_at__isnull=True).update(revoked_at=timezone.now())
        return Response({'detail':'password reset successful'}, status=200)

class LogoutView(APIView):
    permission_classes = (permissions.IsAuthenticated,)

    def post(self, request):
        refresh_token = request.data.get('refresh')
        if not refresh_token:
            return Response({'detail':'refresh token required'}, status=400)
        rt_obj = find_refresh_token(refresh_token)
        if rt_obj:
            rt_obj.revoked_at = timezone.now()
            rt_obj.save()
        return Response(status=205)
