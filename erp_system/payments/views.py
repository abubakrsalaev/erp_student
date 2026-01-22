from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from accounts.models import StudentProfile
from .models import Payment

@login_required
def payments_list(request):
    profile = StudentProfile.objects.get(user=request.user)
    payments = Payment.objects.filter(student=profile)
    return render(request, "payments/payments_list.html", {"payments": payments})

@login_required
def add_payment(request):
    if not request.user.is_teacher:
        return redirect('accounts:dashboard_student')
    if request.method == "POST":
        student_id = request.POST.get("student_id")
        amount = request.POST.get("amount")
        student = StudentProfile.objects.get(id=student_id)
        Payment.objects.create(student=student, amount=amount)
        return redirect("payments:payments_list")
    students = StudentProfile.objects.all()
    return render(request, "payments/add_payment.html", {"students": students})