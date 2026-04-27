from django.contrib import admin
from .models import MentorProfile


@admin.register(MentorProfile)
class MentorProfileAdmin(admin.ModelAdmin):
    list_display = ("user", "headline", "specialties", "hourly_rate", "rating")
    search_fields = ("user__username", "specialties", "headline")
