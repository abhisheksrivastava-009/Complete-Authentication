from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import User, OTP


@admin.register(User)
class UserAdmin(BaseUserAdmin):
    model = User
    list_display = ('email','first_name','last_name','is_staff','is_verified')
    ordering = ('email',)
    search_fields = ('email','first_name','last_name')
    readonly_fields = ('date_joined',)


@admin.register(OTP)
class OTPAdmin(admin.ModelAdmin):
    list_display = ('id','user','purpose','code','created_at','expires_at','used')
    search_fields = ('user__email','code')