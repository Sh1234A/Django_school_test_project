from rest_framework import serializers
from school.models import (
    HeroSection, Department, Teacher, Course, Student,
    Announcement, Event, ContactMessage, SchoolInfo, Testimonial
)


class HeroSectionSerializer(serializers.ModelSerializer):
    class Meta:
        model = HeroSection
        fields = '__all__'


class DepartmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Department
        fields = '__all__'


class TeacherSerializer(serializers.ModelSerializer):
    department_name = serializers.CharField(source='department.name', read_only=True)
    full_name = serializers.CharField(read_only=True)
    
    class Meta:
        model = Teacher
        fields = '__all__'


class CourseSerializer(serializers.ModelSerializer):
    department_name = serializers.CharField(source='department.name', read_only=True)
    teacher_name = serializers.CharField(source='teacher.full_name', read_only=True)
    
    class Meta:
        model = Course
        fields = '__all__'


class StudentSerializer(serializers.ModelSerializer):
    full_name = serializers.CharField(read_only=True)
    sex_display = serializers.CharField(source='get_sex_display', read_only=True)

    # Backward compatibility: allow old clients to POST/PUT `gender`
    gender = serializers.CharField(write_only=True, required=False, allow_blank=True)

    # Override to accept 'M'/'F' or 'Male'/'Female' (case-insensitive)
    sex = serializers.CharField(required=False, allow_blank=True)

    def validate(self, attrs):
        # Prefer `sex` if provided; fallback to `gender`
        raw = attrs.get('sex', '')
        if (raw is None or str(raw).strip() == '') and 'gender' in attrs:
            raw = attrs.get('gender', '')

        raw_str = '' if raw is None else str(raw).strip()

        if raw_str == '':
            # allow blank
            attrs['sex'] = ''
            attrs.pop('gender', None)
            return attrs

        mapping = {
            'M': 'M',
            'MALE': 'M',
            'F': 'F',
            'FEMALE': 'F',
        }
        key = raw_str.upper()
        if key in mapping:
            attrs['sex'] = mapping[key]
        else:
            raise serializers.ValidationError({'sex': "Allowed values: 'M', 'F', 'Male', 'Female'."})

        attrs.pop('gender', None)
        return attrs

    class Meta:
        model = Student
        fields = '__all__'


class AnnouncementSerializer(serializers.ModelSerializer):
    class Meta:
        model = Announcement
        fields = '__all__'


class EventSerializer(serializers.ModelSerializer):
    class Meta:
        model = Event
        fields = '__all__'


class ContactMessageSerializer(serializers.ModelSerializer):
    class Meta:
        model = ContactMessage
        fields = '__all__'


class SchoolInfoSerializer(serializers.ModelSerializer):
    class Meta:
        model = SchoolInfo
        fields = '__all__'


class TestimonialSerializer(serializers.ModelSerializer):
    class Meta:
        model = Testimonial
        fields = '__all__'
