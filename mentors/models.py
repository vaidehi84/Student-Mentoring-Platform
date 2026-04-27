from django.conf import settings
from django.db import models


class MentorProfile(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="mentor_profile")
    headline = models.CharField(max_length=180, blank=True)
    specialties = models.CharField(max_length=255, blank=True)
    hourly_rate = models.DecimalField(max_digits=7, decimal_places=2, default=0.00)
    rating = models.DecimalField(max_digits=3, decimal_places=2, default=0.0)
    availability = models.JSONField(default=list, blank=True)

    def __str__(self):
        return f"{self.user.username} - Mentor"
