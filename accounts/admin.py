from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User




class CustomUserAdmin(UserAdmin):
    fieldsets = UserAdmin.fieldsets + (
        (None, {"fields": ("role", "phone", "department", "designation", "date_of_joining")}),
    )
    list_display = ("username", "email", "role", "department", "designation")

admin.site.register(User, CustomUserAdmin)
