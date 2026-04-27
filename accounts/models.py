from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    ROLE_STUDENT = "student"
    ROLE_MENTOR = "mentor"
    ROLE_ADMIN = "admin"
    ROLE_CHOICES = [
        (ROLE_STUDENT, "Student"),
        (ROLE_MENTOR, "Mentor"),
        (ROLE_ADMIN, "Admin"),
    ]

    role = models.CharField(max_length=16, choices=ROLE_CHOICES, default=ROLE_STUDENT)
    phone = models.CharField(max_length=24, blank=True)
    bio = models.TextField(blank=True)

    def is_student(self):
        return self.role == self.ROLE_STUDENT

    def is_mentor(self):
        return self.role == self.ROLE_MENTOR

    def is_admin_role(self):
        return self.role == self.ROLE_ADMIN
