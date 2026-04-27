from rest_framework import viewsets, permissions
from .models import SessionRecord
from .serializers import SessionRecordSerializer
from accounts.permissions import IsMentor, IsAdminRole


class SessionViewSet(viewsets.ModelViewSet):
    queryset = SessionRecord.objects.all().order_by("-updated_at")
    serializer_class = SessionRecordSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_permissions(self):
        if self.action in ["create", "update", "partial_update"]:
            return [permissions.IsAuthenticated(), IsMentor() | IsAdminRole()]
        return [permissions.IsAuthenticated()]
