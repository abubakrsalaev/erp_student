from django.urls import path
from . import views

urlpatterns = [
    path('groups/', views.my_groups, name='my_groups'),
    path('group/<int:group_id>/', views.group_lessons, name='group_lessons'),
    path('lesson/<int:lesson_id>/', views.lesson_detail, name='lesson_detail'),
    path('submit/<int:assignment_id>/', views.submit_assignment, name='submit_assignment'),

    # teacher
    path('teacher/groups/', views.teacher_groups, name='teacher_groups'),
    path('teacher/group/create/', views.create_group, name='create_group'),
    path('teacher/group/<int:group_id>/', views.group_detail, name='group_detail'),
    path('teacher/group/<int:group_id>/lesson/create/', views.create_lesson, name='create_lesson'),
    path('teacher/lesson/<int:lesson_id>/assignment/create/', views.create_assignment, name='create_assignment'),
    path('teacher/submission/<int:submission_id>/', views.teacher_check, name='teacher_check'),
]