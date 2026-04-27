from rest_framework import viewsets, permissions
from .models import MentorProfile
from .serializers import MentorProfileSerializer
from accounts.permissions import IsMentor, IsAdminRole


class MentorProfileViewSet(viewsets.ModelViewSet):
    queryset = MentorProfile.objects.all().order_by("id")
    serializer_class = MentorProfileSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

    def get_permissions(self):
        if self.action in ["create", "update", "partial_update", "destroy"]:
            return [permissions.IsAuthenticated(), IsMentorOrAdmin()]
        return [permissions.AllowAny()]

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)
