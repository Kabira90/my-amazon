# accounts/admin.py

from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser

class CustomUserAdmin(UserAdmin):
    model = CustomUser
    # Display fields in admin user list
    list_display = ['username', 'email', 'role', 'is_staff', 'is_active']
    
    # Add filter for roles
    list_filter = ['role', 'is_staff', 'is_active']
    
    # Fields to search in admin
    search_fields = ['username', 'email', 'phone']
    
    # Fields to be editable in admin detail page
    fieldsets = (
        (None, {'fields': ('username', 'email', 'password')}),
        ('Personal Info', {'fields': ('first_name', 'last_name', 'phone', 'address')}),
        ('Permissions', {'fields': ('role', 'is_staff', 'is_active', 'is_superuser', 'groups', 'user_permissions')}),
        ('Important Dates', {'fields': ('last_login', 'date_joined')}),
    )
    
    # Fields for creating new user in admin
    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': ('username', 'email', 'role', 'password1', 'password2', 'is_staff', 'is_active')}
        ),
    )

# Register the custom user model in admin
admin.site.register(CustomUser, CustomUserAdmin)
