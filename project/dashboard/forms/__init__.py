from django import forms
from django.forms import SplitDateTimeField
from school.models import (
    Student, Teacher, Course, Department, Announcement, 
    Event, ContactMessage, HeroSection, SchoolInfo, Testimonial
)


class DateInput(forms.DateInput):
    input_type = 'date'
    
    def __init__(self, attrs=None, format=None):
        default_attrs = {'class': 'date-input'}
        if attrs:
            default_attrs.update(attrs)
        super().__init__(attrs=default_attrs, format=format or '%Y-%m-%d')


class TimeInput(forms.TimeInput):
    input_type = 'time'
    
    def __init__(self, attrs=None, format=None):
        default_attrs = {'class': 'time-input'}
        if attrs:
            default_attrs.update(attrs)
        super().__init__(attrs=default_attrs, format=format or '%H:%M')


class CustomSplitDateTimeWidget(forms.SplitDateTimeWidget):
    
    
    def __init__(self, attrs=None, date_format='%Y-%m-%d', time_format='%H:%M'):
        widgets = [
            DateInput(format=date_format),
            TimeInput(format=time_format),
        ]
        super(forms.SplitDateTimeWidget, self).__init__(widgets, attrs)


class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ['student_id', 'first_name', 'last_name', 'email', 'phone', 'photo', 
                  'date_of_birth', 'sex', 'address', 'enrolled_courses', 'is_active']
        widgets = {
            'date_of_birth': DateInput(),
            'address': forms.Textarea(attrs={'rows': 3}),
            'enrolled_courses': forms.SelectMultiple(attrs={'class': 'select-multiple'}),
        }


class TeacherForm(forms.ModelForm):
    class Meta:
        model = Teacher
        fields = ['first_name', 'last_name', 'email', 'phone', 'photo', 
                  'department', 'qualification', 'bio', 'is_active']
        widgets = {
            'bio': forms.Textarea(attrs={'rows': 4}),
        }


class CourseForm(forms.ModelForm):
    class Meta:
        model = Course
        fields = ['name', 'code', 'description', 'department', 'teacher', 
                  'credits', 'level', 'duration', 'image', 'is_active']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 4}),
        }


class DepartmentForm(forms.ModelForm):
    class Meta:
        model = Department
        fields = ['name', 'description', 'icon', 'head_of_department', 'is_active']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 4}),
        }


class AnnouncementForm(forms.ModelForm):
    expiry_date = SplitDateTimeField(
        required=False,
        widget=CustomSplitDateTimeWidget()
    )
    
    class Meta:
        model = Announcement
        fields = ['title', 'content', 'image', 'priority', 'author', 'is_published', 'expiry_date']
        widgets = {
            'content': forms.Textarea(attrs={'rows': 5}),
        }


class EventForm(forms.ModelForm):
    start_date = SplitDateTimeField(
        required=True,
        widget=CustomSplitDateTimeWidget()
    )
    end_date = SplitDateTimeField(
        required=False,
        widget=CustomSplitDateTimeWidget()
    )
    
    class Meta:
        model = Event
        fields = ['title', 'description', 'event_type', 'start_date', 'end_date', 
                  'location', 'image', 'is_public']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 4}),
        }


class ContactMessageForm(forms.ModelForm):
    class Meta:
        model = ContactMessage
        fields = ['name', 'email', 'phone', 'subject', 'message', 'is_read']
        widgets = {
            'message': forms.Textarea(attrs={'rows': 5}),
        }


class HeroSectionForm(forms.ModelForm):
    class Meta:
        model = HeroSection
        fields = ['title', 'subtitle', 'hero_image', 'primary_button_text', 
                  'secondary_button_text', 'is_active']


class SchoolInfoForm(forms.ModelForm):
    class Meta:
        model = SchoolInfo
        fields = ['name', 'tagline', 'about', 'address', 'phone', 'email', 'website',
                  'logo', 'founded_year', 'total_students', 'total_teachers', 'total_courses',
                  'facebook', 'twitter', 'instagram', 'linkedin']
        widgets = {
            'about': forms.Textarea(attrs={'rows': 5}),
            'address': forms.Textarea(attrs={'rows': 3}),
        }


class TestimonialForm(forms.ModelForm):
    class Meta:
        model = Testimonial
        fields = ['name', 'role', 'photo', 'content', 'rating', 'is_active']
        widgets = {
            'content': forms.Textarea(attrs={'rows': 4}),
        }
