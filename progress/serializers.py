from rest_framework import serializers
from .models import ProgressEntry


class ProgressEntrySerializer(serializers.ModelSerializer):
    class Meta:
        model = ProgressEntry
        fields = ["id", "student", "mentor", "title", "description", "completed", "created_at"]
        read_only_fields = ["created_at"]
