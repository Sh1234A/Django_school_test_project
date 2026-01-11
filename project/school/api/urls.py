from django.urls import path, include
from rest_framework import routers

from school.api.views import (
    HeroSectionViewSet, DepartmentViewSet, TeacherViewSet,
    CourseViewSet, StudentViewSet, AnnouncementViewSet,
    EventViewSet, ContactMessageViewSet, SchoolInfoViewSet,
    TestimonialViewSet
)

router = routers.DefaultRouter()
router.register('hero-sections', HeroSectionViewSet)
router.register('departments', DepartmentViewSet)
router.register('teachers', TeacherViewSet)
router.register('courses', CourseViewSet)
router.register('students', StudentViewSet)
router.register('announcements', AnnouncementViewSet)
router.register('events', EventViewSet)
router.register('contact-messages', ContactMessageViewSet)
router.register('school-info', SchoolInfoViewSet)
router.register('testimonials', TestimonialViewSet)

urlpatterns = []
urlpatterns += router.urls
