from rest_framework import serializers
from .models import Booking
from accounts.serializers import UserSerializer


class BookingSerializer(serializers.ModelSerializer):
    student_info = UserSerializer(source="student", read_only=True)
    mentor_info = UserSerializer(source="mentor", read_only=True)

    class Meta:
        model = Booking
        fields = ["id", "student", "student_info", "mentor", "mentor_info", "session_date", "topic", "notes", "status", "created_at"]
        read_only_fields = ["student", "created_at"]
