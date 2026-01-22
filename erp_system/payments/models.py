from django.db import models
from django.conf import settings
from django.utils.timezone import now

User = settings.AUTH_USER_MODEL


class Payment(models.Model):
    STATUS_CHOICES = (
        ('pending', 'В ожидании'),
        ('paid', 'Оплачено'),
        ('cancelled', 'Отменено'),
    )

    METHOD_CHOICES = (
        ('cash', 'Наличные'),
        ('card', 'Карта'),
        ('transfer', 'Перевод'),
    )

    student = models.ForeignKey(User, on_delete=models.CASCADE, related_name='payments')
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    method = models.CharField(max_length=20, choices=METHOD_CHOICES)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    comment = models.TextField(blank=True, null=True)

    created_at = models.DateTimeField(default=now)
    updated_at = models.DateTimeField(auto_now=True)

    def mark_paid(self):
        self.status = 'paid'
        self.save()

    def __str__(self):
        return f"{self.student} - {self.amount}"