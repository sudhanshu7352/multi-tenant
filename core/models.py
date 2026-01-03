from django.db import models
from django.contrib.auth.models import AbstractUser

class Roles(models.TextChoices):
    MANAGER = "MANAGER"
    REPORTEE = "REPORTEE"

class User(AbstractUser):
    username = models.CharField(max_length=50, unique=True)
    role = models.CharField(max_length=20, choices=Roles.choices)
    company = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    USERNAME_FIELD = "username"
    REQUIRED_FIELDS = []

    def __str__(self):
        return f"{self.username} ({self.role})"


class TaskStatus(models.TextChoices):
    DEV = "DEV"
    TEST = "TEST"
    STUCK = "STUCK"
    COMPLETED = "COMPLETED"

class Task(models.Model):
    title = models.CharField(max_length=150)
    description = models.TextField()
    status = models.CharField(
        max_length=20, choices=TaskStatus.choices, default=TaskStatus.DEV
    )
    categories = models.JSONField(default=list)

    assigned_to = models.ForeignKey(
        User, on_delete=models.CASCADE, related_name="tasks"
    )
    created_by = models.ForeignKey(
        User, on_delete=models.CASCADE, related_name="created_tasks"
    )

    company = models.CharField(max_length=100)

    is_deleted = models.BooleanField(default=False)   # Soft delete (Bonus)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def soft_delete(self):
        self.is_deleted = True
        self.save()

    def __str__(self):
        return self.title
