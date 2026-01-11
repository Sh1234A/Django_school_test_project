from django.shortcuts import render, get_object_or_404
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from django.utils import timezone

from school.models import (
    HeroSection, Department, Teacher, Course, Student,
    Announcement, Event, ContactMessage, SchoolInfo, Testimonial
)


def home(request):
    #Homepage view
    hero_section = HeroSection.objects.filter(is_active=True).first()
    school_info = SchoolInfo.objects.first()
    departments = Department.objects.filter(is_active=True)[:6]
    featured_courses = Course.objects.filter(is_active=True)[:4]
    announcements = Announcement.objects.filter(is_published=True)[:3]

    # FIX: include events happening today even if earlier than current time
    upcoming_events = Event.objects.filter(
        is_public=True,
        start_date__date__gte=timezone.localdate()
    )[:3]

    testimonials = Testimonial.objects.filter(is_active=True)[:3]
    teachers = Teacher.objects.filter(is_active=True)[:4]

    # Get statistics
    stats = {
        'total_students': Student.objects.filter(is_active=True).count(),
        'total_teachers': Teacher.objects.filter(is_active=True).count(),
        'total_courses': Course.objects.filter(is_active=True).count(),
        'total_departments': Department.objects.filter(is_active=True).count(),
    }

    context = {
        'hero_section': hero_section,
        'school_info': school_info,
        'departments': departments,
        'featured_courses': featured_courses,
        'announcements': announcements,
        'upcoming_events': upcoming_events,
        'testimonials': testimonials,
        'teachers': teachers,
        'stats': stats,
    }
    return render(request, 'pages/home.html', context)


def about(request):
    #About page view
    school_info = SchoolInfo.objects.first()
    teachers = Teacher.objects.filter(is_active=True)
    testimonials = Testimonial.objects.filter(is_active=True)

    stats = {
        'total_students': Student.objects.filter(is_active=True).count(),
        'total_teachers': Teacher.objects.filter(is_active=True).count(),
        'total_courses': Course.objects.filter(is_active=True).count(),
        'total_departments': Department.objects.filter(is_active=True).count(),
    }

    context = {
        'school_info': school_info,
        'teachers': teachers,
        'testimonials': testimonials,
        'stats': stats,
    }
    return render(request, 'pages/about.html', context)


def courses(request):
    #Courses listing page
    courses = Course.objects.filter(is_active=True).select_related('department', 'teacher')
    departments = Department.objects.filter(is_active=True)

    # Filter by department if provided
    department_id = request.GET.get('department')
    if department_id:
        courses = courses.filter(department_id=department_id)

    # Filter by level if provided
    level = request.GET.get('level')
    if level:
        courses = courses.filter(level=level)

    context = {
        'courses': courses,
        'departments': departments,
        'selected_department': department_id,
        'selected_level': level,
    }
    return render(request, 'pages/courses.html', context)


def course_detail(request, pk):
    #Course detail page
    course = get_object_or_404(Course, pk=pk, is_active=True)
    related_courses = Course.objects.filter(
        department=course.department, is_active=True
    ).exclude(pk=pk)[:3]

    context = {
        'course': course,
        'related_courses': related_courses,
    }
    return render(request, 'pages/course_detail.html', context)


def teachers(request):
    #Teachers listing page
    teachers = Teacher.objects.filter(is_active=True).select_related('department')
    departments = Department.objects.filter(is_active=True)

    # Filter by department if provided
    department_id = request.GET.get('department')
    if department_id:
        teachers = teachers.filter(department_id=department_id)

    context = {
        'teachers': teachers,
        'departments': departments,
        'selected_department': department_id,
    }
    return render(request, 'pages/teachers.html', context)


def teacher_detail(request, pk):
    #Teacher detail page
    teacher = get_object_or_404(Teacher, pk=pk, is_active=True)
    courses = Course.objects.filter(teacher=teacher, is_active=True)

    context = {
        'teacher': teacher,
        'courses': courses,
    }
    return render(request, 'pages/teacher_detail.html', context)


def events(request):
    #Events listing page
    events = Event.objects.filter(is_public=True)

    # Filter by type if provided
    event_type = request.GET.get('type')
    if event_type:
        events = events.filter(event_type=event_type)

    # Filter by time
    time_filter = request.GET.get('time', 'upcoming')

    # FIX: upcoming/past based on DATE (today counts as upcoming)
    if time_filter == 'upcoming':
        events = events.filter(start_date__date__gte=timezone.localdate())
    elif time_filter == 'past':
        events = events.filter(start_date__date__lt=timezone.localdate())

    context = {
        'events': events,
        'selected_type': event_type,
        'selected_time': time_filter,
    }
    return render(request, 'pages/events.html', context)


def announcements(request):
    #Announcements listing page
    announcements = Announcement.objects.filter(is_published=True)

    # Filter by priority if provided
    priority = request.GET.get('priority')
    if priority:
        announcements = announcements.filter(priority=priority)

    context = {
        'announcements': announcements,
        'selected_priority': priority,
    }
    return render(request, 'pages/announcements.html', context)


def contact(request):
    #Contact page view
    school_info = SchoolInfo.objects.first()

    context = {
        'school_info': school_info,
    }
    return render(request, 'pages/contact.html', context)


@require_POST
def submit_contact(request):
    #Handle contact form submission
    try:
        ContactMessage.objects.create(
            name=request.POST.get('name'),
            email=request.POST.get('email'),
            phone=request.POST.get('phone', ''),
            subject=request.POST.get('subject'),
            message=request.POST.get('message'),
        )
        return JsonResponse({'success': True, 'message': 'Message sent successfully!'})
    except Exception as e:
        return JsonResponse({'success': False, 'message': str(e)}, status=400)
