from rest_framework import viewsets, permissions
from .models import ProgressEntry
from .serializers import ProgressEntrySerializer
from accounts.permissions import IsStudent, IsMentor, IsAdminRole


class ProgressEntryViewSet(viewsets.ModelViewSet):
    queryset = ProgressEntry.objects.all().order_by("-created_at")
    serializer_class = ProgressEntrySerializer

    def get_permissions(self):
        if self.action in ["create"]:
            return [permissions.IsAuthenticated(), IsStudentOrMentor()]
        if self.action in ["update", "partial_update"]:
            return [permissions.IsAuthenticated(), IsMentorOrAdmin()]
        return [permissions.IsAuthenticated()]

    def get_queryset(self):
        user = self.request.user
        if user.role == user.ROLE_STUDENT:
            return ProgressEntry.objects.filter(student=user)
        if user.role == user.ROLE_MENTOR:
            return ProgressEntry.objects.filter(mentor=user)
        return ProgressEntry.objects.all()
