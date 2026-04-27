from rest_framework import serializers
from .models import Review


class ReviewSerializer(serializers.ModelSerializer):
    class Meta:
        model = Review
        fields = ["id", "booking", "student", "mentor", "rating", "comment", "created_at"]
        read_only_fields = ["student", "mentor", "created_at"]
