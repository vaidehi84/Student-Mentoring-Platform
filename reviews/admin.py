from django.contrib import admin
from .models import Review


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ("booking", "student", "mentor", "rating", "created_at")
    search_fields = ("booking__topic", "student__username", "mentor__username")
