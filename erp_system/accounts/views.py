from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages

from .models import User, StudentProfile
from .forms import StudentCreateForm


def login_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard')

    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:
            login(request, user)
            return redirect('dashboard')
        else:
            messages.error(request, 'Неверный логин или пароль')

    return render(request, 'accounts/login.html')


@login_required
def logout_view(request):
    logout(request)
    return redirect('login')


@login_required
def dashboard_redirect(request):
    if request.user.role in ['teacher', 'admin']:
        return redirect('teacher_dashboard')
    return redirect('student_dashboard')


@login_required
def teacher_dashboard(request):
    # Статистика
    groups = request.user.education_groups.all()
    students = User.objects.filter(role='student')
    return render(request, 'accounts/teacher_dashboard.html', {
        'groups': groups,
        'students': students
    })


@login_required
def student_dashboard(request):
    profile = StudentProfile.objects.get(user=request.user)
    return render(request, 'accounts/student_dashboard.html', {
        'profile': profile
    })


@login_required
def create_student(request):
    if not request.user.is_teacher() and not request.user.is_admin():
        messages.error(request, 'Нет доступа')
        return redirect('dashboard')

    if request.method == 'POST':
        form = StudentCreateForm(request.POST)

        if form.is_valid():
            student = form.save(commit=False)
            student.role = 'student'
            student.set_password(form.cleaned_data['password'])
            student.save()

            StudentProfile.objects.create(user=student)

            messages.success(request, f'Студент {student.username} создан')
            return redirect('students_list')
    else:
        form = StudentCreateForm()

    return render(request, 'accounts/create_student.html', {'form': form})


@login_required
def students_list(request):
    if not request.user.is_teacher() and not request.user.is_admin():
        return redirect('dashboard')

    students = User.objects.filter(role='student').order_by('-date_joined')
    return render(request, 'accounts/students_list.html', {'students': students})


@login_required
def delete_student(request, student_id):
    if not request.user.is_teacher() and not request.user.is_admin():
        return redirect('dashboard')

    student = get_object_or_404(User, id=student_id, role='student')

    if request.method == 'POST':
        student.delete()
        messages.success(request, 'Студент удалён')
        return redirect('students_list')

    return render(request, 'accounts/confirm_delete.html', {'student': student})