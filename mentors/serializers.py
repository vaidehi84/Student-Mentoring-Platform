from rest_framework import serializers
from .models import MentorProfile


class MentorProfileSerializer(serializers.ModelSerializer):
    username = serializers.CharField(source="user.username", read_only=True)
    email = serializers.EmailField(source="user.email", read_only=True)

    class Meta:
        model = MentorProfile
        fields = ["id", "username", "email", "headline", "specialties", "hourly_rate", "rating", "availability"]
