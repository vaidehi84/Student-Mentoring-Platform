from django.contrib import admin
from .models import SessionRecord


@admin.register(SessionRecord)
class SessionRecordAdmin(admin.ModelAdmin):
    list_display = ("booking", "completed", "updated_at")
    search_fields = ("booking__topic",)
