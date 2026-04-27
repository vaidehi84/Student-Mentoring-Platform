from django.contrib import admin
from .models import ProgressEntry


@admin.register(ProgressEntry)
class ProgressEntryAdmin(admin.ModelAdmin):
    list_display = ("title", "student", "mentor", "completed", "created_at")
    list_filter = ("completed",)
