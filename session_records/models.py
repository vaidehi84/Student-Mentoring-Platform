from django.db import models
from bookings.models import Booking


class SessionRecord(models.Model):
    booking = models.OneToOneField(Booking, on_delete=models.CASCADE, related_name="session_record")
    summary = models.TextField(blank=True)
    notes = models.TextField(blank=True)
    completed = models.BooleanField(default=False)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Session for booking {self.booking.id}"
