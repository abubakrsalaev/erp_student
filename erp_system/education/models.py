from django.db import models
from django.conf import settings
from django.utils.timezone import now

User = settings.AUTH_USER_MODEL


class Group(models.Model):
    name = models.CharField(max_length=150)
    description = models.TextField()

    teacher = models.ForeignKey(User, on_delete=models.CASCADE, related_name='education_groups')

    start_date = models.DateField()
    end_date = models.DateField()

    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(default=now)
    updated_at = models.DateTimeField(auto_now=True)

    def student_count(self):
        return self.students.filter(is_active=True).count()

    def __str__(self):
        return self.name


class GroupStudent(models.Model):
    group = models.ForeignKey(Group, on_delete=models.CASCADE, related_name='students')
    student = models.ForeignKey(User, on_delete=models.CASCADE, related_name='student_groups')

    joined_at = models.DateTimeField(default=now)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.student} → {self.group}"


class Lesson(models.Model):
    group = models.ForeignKey(Group, on_delete=models.CASCADE, related_name='lessons')

    title = models.CharField(max_length=255)
    description = models.TextField()

    video = models.FileField(upload_to='education/videos/', blank=True, null=True)
    material = models.FileField(upload_to='education/materials/', blank=True, null=True)

    lesson_date = models.DateField()
    order = models.PositiveIntegerField(default=1)

    is_visible = models.BooleanField(default=True)
    created_at = models.DateTimeField(default=now)
    updated_at = models.DateTimeField(auto_now=True)

    def has_video(self):
        return bool(self.video)

    def __str__(self):
        return f"{self.group.name} | {self.title}"


class Assignment(models.Model):
    lesson = models.ForeignKey(Lesson, on_delete=models.CASCADE, related_name='assignments')

    title = models.CharField(max_length=255)
    description = models.TextField()

    max_score = models.PositiveIntegerField(default=100)
    deadline = models.DateTimeField()

    created_at = models.DateTimeField(default=now)
    updated_at = models.DateTimeField(auto_now=True)

    def is_expired(self):
        return now() > self.deadline

    def __str__(self):
        return self.title


class Submission(models.Model):
    STATUS_CHOICES = (
        ('not_done', 'Не выполнено'),
        ('sent', 'Отправлено'),
        ('returned', 'Возвращено'),
        ('accepted', 'Принято'),
    )

    assignment = models.ForeignKey(Assignment, on_delete=models.CASCADE, related_name='submissions')
    student = models.ForeignKey(User, on_delete=models.CASCADE, related_name='submissions')

    file = models.FileField(upload_to='education/submissions/', blank=True, null=True)
    score = models.IntegerField(null=True, blank=True)
    comment = models.TextField(blank=True, null=True)

    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='sent')
    created_at = models.DateTimeField(default=now)
    updated_at = models.DateTimeField(auto_now=True)

    def accept(self, score):
        self.score = score
        self.status = 'accepted'
        self.save()

    def return_back(self, comment):
        self.comment = comment
        self.status = 'returned'
        self.save()

    def __str__(self):
        return f"{self.student} | {self.assignment}"