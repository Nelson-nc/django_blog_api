from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User


class CustomUserAdmin(UserAdmin):
    model = User
    list_display = ['username', 'email', 'is_staff', 'is_active']
    list_display_links = ['username', 'email']
    list_filter = ['is_staff', 'is_active']
    fieldsets = [
        (None, {'fields': ['username', 'email', 'password']}),
        ('Permissions', {'fields': ['is_active', 'is_staff', 'is_superuser', 'groups', 'user_permissions']}),
    ]
    ordering = ['email']


admin.site.register(User, CustomUserAdmin)
