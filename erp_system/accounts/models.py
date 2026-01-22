from django.contrib.auth.models import AbstractUser
from django.db import models
from django.utils.timezone import now


class User(AbstractUser):
    ROLE_CHOICES = (
        ('admin', 'Администратор'),
        ('teacher', 'Учитель'),
        ('student', 'Студент'),
    )

    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='student')
    phone = models.CharField(max_length=20, blank=True, null=True)
    avatar = models.ImageField(upload_to='avatars/', blank=True, null=True)

    created_at = models.DateTimeField(default=now)
    updated_at = models.DateTimeField(auto_now=True)

    is_active_student = models.BooleanField(default=True)

    def is_teacher(self):
        return self.role == 'teacher'

    def is_student(self):
        return self.role == 'student'

    def is_admin(self):
        return self.role == 'admin'

    def full_name(self):
        return f"{self.first_name} {self.last_name}"

    def __str__(self):
        return self.username


class StudentProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='student_profile')

    total_score = models.IntegerField(default=0)
    balance = models.DecimalField(default=0, max_digits=10, decimal_places=2)

    enrollment_date = models.DateField(default=now)
    is_graduated = models.BooleanField(default=False)
    notes = models.TextField(blank=True, null=True)

    def add_score(self, score):
        self.total_score += score
        self.save()

    def reset_score(self):
        self.total_score = 0
        self.save()

    def add_balance(self, amount):
        self.balance += amount
        self.save()

    def __str__(self):
        return f"StudentProfile: {self.user.username}"