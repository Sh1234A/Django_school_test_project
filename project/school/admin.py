from django.contrib import admin
from school.models import (
    HeroSection, Department, Teacher, Course, Student,
    Announcement, Event, ContactMessage, SchoolInfo, Testimonial
)


@admin.register(HeroSection)
class HeroSectionAdmin(admin.ModelAdmin):
    list_display = ['title', 'is_active']
    list_filter = ['is_active']


@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):
    list_display = ['name', 'head_of_department', 'is_active', 'created_at']
    list_filter = ['is_active']
    search_fields = ['name', 'description']


@admin.register(Teacher)
class TeacherAdmin(admin.ModelAdmin):
    list_display = ['full_name', 'email', 'department', 'qualification', 'is_active']
    list_filter = ['is_active', 'department']
    search_fields = ['first_name', 'last_name', 'email']
    
    def full_name(self, obj):
        return f"{obj.first_name} {obj.last_name}"
    full_name.short_description = 'Name'



@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ['code', 'name', 'department', 'teacher', 'credits', 'level', 'is_active']
    list_filter = ['is_active', 'level', 'department']
    search_fields = ['name', 'code', 'description']


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ['student_id', 'full_name', 'email', 'sex_display', 'enrollment_date', 'is_active']
    list_filter = ['is_active', 'sex', 'enrollment_date']
    search_fields = ['student_id', 'first_name', 'last_name', 'email']
    filter_horizontal = ['enrolled_courses']
    
    def full_name(self, obj):
        return f"{obj.first_name} {obj.last_name}"
    full_name.short_description = 'Name'

    def sex_display(self, obj):
        return obj.get_sex_display() if obj.sex else ''
    sex_display.short_description = 'Sex'


@admin.register(Announcement)
class AnnouncementAdmin(admin.ModelAdmin):
    list_display = ['title', 'priority', 'author', 'is_published', 'publish_date']
    list_filter = ['is_published', 'priority', 'publish_date']
    search_fields = ['title', 'content']


@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = ['title', 'event_type', 'start_date', 'location', 'is_public']
    list_filter = ['is_public', 'event_type', 'start_date']
    search_fields = ['title', 'description', 'location']


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ['name', 'email', 'subject', 'is_read', 'created_at']
    list_filter = ['is_read', 'created_at']
    search_fields = ['name', 'email', 'subject', 'message']


@admin.register(SchoolInfo)
class SchoolInfoAdmin(admin.ModelAdmin):
    list_display = ['name', 'email', 'phone', 'founded_year']


@admin.register(Testimonial)
class TestimonialAdmin(admin.ModelAdmin):
    list_display = ['name', 'role', 'rating', 'is_active', 'created_at']
    list_filter = ['is_active', 'rating']
    search_fields = ['name', 'content']
