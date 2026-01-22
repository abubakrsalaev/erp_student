from django.contrib import admin
from .models import (
    Group,
    GroupStudent,
    Lesson,
    Assignment,
    Submission
)


@admin.register(Group)
class GroupAdmin(admin.ModelAdmin):
    list_display = (
        'name',
        'teacher',
        'start_date',
        'end_date',
        'is_active'
    )

    list_filter = (
        'is_active',
        'start_date'
    )

    search_fields = (
        'name',
        'teacher__username'
    )

    ordering = (
        'start_date',
    )


@admin.register(GroupStudent)
class GroupStudentAdmin(admin.ModelAdmin):
    list_display = (
        'group',
        'student',
        'joined_at',
        'is_active'
    )

    list_filter = (
        'is_active',
    )

    search_fields = (
        'student__username',
        'group__name'
    )


@admin.register(Lesson)
class LessonAdmin(admin.ModelAdmin):
    list_display = (
        'title',
        'group',
        'lesson_date',
        'order',
        'is_visible'
    )

    list_filter = (
        'group',
        'lesson_date',
        'is_visible'
    )

    ordering = (
        'group',
        'order'
    )

    search_fields = (
        'title',
    )


@admin.register(Assignment)
class AssignmentAdmin(admin.ModelAdmin):
    list_display = (
        'title',
        'lesson',
        'deadline',
        'max_score'
    )

    list_filter = (
        'lesson',
    )

    search_fields = (
        'title',
    )


@admin.register(Submission)
class SubmissionAdmin(admin.ModelAdmin):
    list_display = (
        'assignment',
        'student',
        'status',
        'score',
        'created_at'
    )

    list_filter = (
        'status',
    )

    search_fields = (
        'student__username',
    )