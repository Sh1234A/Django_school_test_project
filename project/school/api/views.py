from rest_framework import viewsets, filters
from rest_framework.decorators import action
from rest_framework.response import Response

from school.models import (
    HeroSection, Department, Teacher, Course, Student,
    Announcement, Event, ContactMessage, SchoolInfo, Testimonial
)
from . import serializers


class HeroSectionViewSet(viewsets.ModelViewSet):
    #API endpoint for Hero Section management
    queryset = HeroSection.objects.filter(is_active=True)
    serializer_class = serializers.HeroSectionSerializer


class DepartmentViewSet(viewsets.ModelViewSet):
    #API endpoint for Department management
    queryset = Department.objects.filter(is_active=True)
    serializer_class = serializers.DepartmentSerializer
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['name', 'description']
    ordering_fields = ['name', 'created_at']


class TeacherViewSet(viewsets.ModelViewSet):
    #API endpoint for Teacher management
    queryset = Teacher.objects.filter(is_active=True).select_related('department')
    serializer_class = serializers.TeacherSerializer
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['first_name', 'last_name', 'email', 'qualification']
    ordering_fields = ['first_name', 'last_name', 'joined_date']

    @action(detail=False, methods=['get'])
    def by_department(self, request):
        #Get teachers grouped by department
        department_id = request.query_params.get('department_id')
        if department_id:
            teachers = self.queryset.filter(department_id=department_id)
            serializer = self.get_serializer(teachers, many=True)
            return Response(serializer.data)
        return Response({'error': 'department_id parameter required'}, status=400)


class CourseViewSet(viewsets.ModelViewSet):
    #API endpoint for Course management
    queryset = Course.objects.filter(is_active=True).select_related('department', 'teacher')
    serializer_class = serializers.CourseSerializer
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['name', 'code', 'description']
    ordering_fields = ['name', 'code', 'credits', 'created_at']

    @action(detail=False, methods=['get'])
    def by_level(self, request):
        #Get courses filtered by level
        level = request.query_params.get('level')
        if level:
            courses = self.queryset.filter(level=level)
            serializer = self.get_serializer(courses, many=True)
            return Response(serializer.data)
        return Response({'error': 'level parameter required'}, status=400)


class StudentViewSet(viewsets.ModelViewSet):
    #API endpoint for Student management
    queryset = Student.objects.filter(is_active=True)
    serializer_class = serializers.StudentSerializer
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['student_id', 'first_name', 'last_name', 'email']
    ordering_fields = ['student_id', 'first_name', 'enrollment_date']


class AnnouncementViewSet(viewsets.ModelViewSet):
    #API endpoint for Announcement management
    queryset = Announcement.objects.filter(is_published=True)
    serializer_class = serializers.AnnouncementSerializer
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['title', 'content']
    ordering_fields = ['publish_date', 'priority']

    @action(detail=False, methods=['get'])
    def urgent(self, request):
        #Get urgent announcements only
        urgent = self.queryset.filter(priority='urgent')
        serializer = self.get_serializer(urgent, many=True)
        return Response(serializer.data)


class EventViewSet(viewsets.ModelViewSet):
    #API endpoint for Event management
    queryset = Event.objects.filter(is_public=True)
    serializer_class = serializers.EventSerializer
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['title', 'description', 'location']
    ordering_fields = ['start_date', 'event_type']

    @action(detail=False, methods=['get'])
    def upcoming(self, request):
        #Get upcoming events
        from django.utils import timezone
        # FIX: include events happening today even if earlier than current time
        upcoming = self.queryset.filter(start_date__date__gte=timezone.localdate())
        serializer = self.get_serializer(upcoming, many=True)
        return Response(serializer.data)


class ContactMessageViewSet(viewsets.ModelViewSet):
    #API endpoint for Contact Message management
    queryset = ContactMessage.objects.all()
    serializer_class = serializers.ContactMessageSerializer
    filter_backends = [filters.OrderingFilter]
    ordering_fields = ['created_at', 'is_read']


class SchoolInfoViewSet(viewsets.ModelViewSet):
    #API endpoint for School Information management
    queryset = SchoolInfo.objects.all()
    serializer_class = serializers.SchoolInfoSerializer


class TestimonialViewSet(viewsets.ModelViewSet):
    #API endpoint for Testimonial management
    queryset = Testimonial.objects.filter(is_active=True)
    serializer_class = serializers.TestimonialSerializer
    filter_backends = [filters.OrderingFilter]
    ordering_fields = ['created_at', 'rating']
