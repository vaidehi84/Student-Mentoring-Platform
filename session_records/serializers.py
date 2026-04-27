from rest_framework import serializers
from .models import SessionRecord


class SessionRecordSerializer(serializers.ModelSerializer):
    class Meta:
        model = SessionRecord
        fields = ["id", "booking", "summary", "notes", "completed", "updated_at"]
        read_only_fields = ["updated_at"]
