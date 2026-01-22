from django.contrib import admin
from .models import User, StudentProfile


@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ('username', 'email', 'role', 'is_staff', 'is_active')
    list_filter = ('role', 'is_staff', 'is_active')
    search_fields = ('username', 'email')


@admin.register(StudentProfile)
class StudentProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'total_score', 'balance', 'enrollment_date', 'is_graduated')
    list_filter = ('is_graduated',)
    search_fields = ('user__username',)