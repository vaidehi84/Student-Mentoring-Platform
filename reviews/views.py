from rest_framework import viewsets, permissions
from .models import Review
from .serializers import ReviewSerializer
from accounts.permissions import IsStudent, IsAdminRole


class ReviewViewSet(viewsets.ModelViewSet):
    queryset = Review.objects.all().order_by("-created_at")
    serializer_class = ReviewSerializer

    def get_permissions(self):
        if self.action == "create":
            return [permissions.IsAuthenticated(), IsStudent()]
        if self.action in ["update", "partial_update", "destroy"]:
            return [permissions.IsAuthenticated(), IsAdminRole()]
        return [permissions.AllowAny()]

    def perform_create(self, serializer):
        serializer.save(student=self.request.user)
