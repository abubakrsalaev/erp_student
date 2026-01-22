from django.urls import path
from . import views

urlpatterns = [
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),

    path('dashboard/', views.dashboard_redirect, name='dashboard'),

    path('students/', views.students_list, name='students_list'),
    path('students/create/', views.create_student, name='create_student'),
    path('students/delete/<int:student_id>/', views.delete_student, name='delete_student'),

    # teacher
    path('dashboard/teacher/', views.teacher_dashboard, name='teacher_dashboard'),

    # student
    path('dashboard/student/', views.student_dashboard, name='student_dashboard'),
]