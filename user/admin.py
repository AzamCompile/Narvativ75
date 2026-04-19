from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser

@admin.register(CustomUser)
class CustomUserAdmin(UserAdmin):
    fieldsets = UserAdmin.fieldsets + (
        ('Qo‘shimcha ma’lumotlar', {
            'fields': ('phone_number', 'birth_date'),
        }),
    )

    list_display = (
        'id', 'username', 'email',
        'phone_number', 'birth_date',
        'is_staff', 'is_active'
    )