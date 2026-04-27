from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from mentors.views import MentorProfileViewSet
from bookings.views import BookingViewSet
from session_records.views import SessionViewSet
from reviews.views import ReviewViewSet
from progress.views import ProgressEntryViewSet
from notifications.views import NotificationViewSet

router = DefaultRouter()
router.register(r"mentors", MentorProfileViewSet, basename="mentor")
router.register(r"bookings", BookingViewSet, basename="booking")
router.register(r"sessions", SessionViewSet, basename="session")
router.register(r"reviews", ReviewViewSet, basename="review")
router.register(r"progress", ProgressEntryViewSet, basename="progress")
router.register(r"notifications", NotificationViewSet, basename="notification")

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/", include(router.urls)),
    path("api/auth/", include("accounts.urls")),
]
