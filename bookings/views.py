from rest_framework import viewsets, permissions
from .models import Booking
from .serializers import BookingSerializer
from accounts.permissions import IsStudent, IsMentor, IsAdminRole


class BookingViewSet(viewsets.ModelViewSet):
    queryset = Booking.objects.all().order_by("-created_at")
    serializer_class = BookingSerializer

    def get_permissions(self):
        if self.action in ["create"]:
            return [permissions.IsAuthenticated(), IsStudent()]
        if self.action in ["update", "partial_update"]:
            return [permissions.IsAuthenticated(), IsMentorOrAdmin()]
        if self.action == "destroy":
            return [permissions.IsAuthenticated(), IsAdminRole()]
        return [permissions.IsAuthenticated()]

    def perform_create(self, serializer):
        serializer.save(student=self.request.user)

    def get_queryset(self):
        user = self.request.user
        if user.is_authenticated:
            if user.role == user.ROLE_STUDENT:
                return Booking.objects.filter(student=user)
            if user.role == user.ROLE_MENTOR:
                return Booking.objects.filter(mentor=user)
        return Booking.objects.none()
