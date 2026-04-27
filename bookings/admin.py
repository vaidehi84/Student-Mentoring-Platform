from django.contrib import admin
from .models import Booking


@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ("student", "mentor", "topic", "session_date", "status")
    list_filter = ("status",)
    search_fields = ("student__username", "mentor__username", "topic")
