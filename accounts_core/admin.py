from django.contrib import admin
from .models import User, OTP, DeviceSession, RefreshToken, AuditLog

@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ('email','is_staff','is_verified','date_joined')
    search_fields = ('email','first_name','last_name')

admin.site.register(OTP)
admin.site.register(DeviceSession)
admin.site.register(RefreshToken)
admin.site.register(AuditLog)
