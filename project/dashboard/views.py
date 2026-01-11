import json
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login, logout
from django.shortcuts import render, redirect
from django.http import JsonResponse
from django.db.models import Count, Q
from django.urls import reverse
from django.utils import timezone
from datetime import timedelta

from school.models import (
    HeroSection, Department, Teacher, Course, Student,
    Announcement, Event, ContactMessage, SchoolInfo, Testimonial, ActivityLog
)


@login_required
def dashboard_home(request):
    
    
    now = timezone.now()
    last_month = now - timedelta(days=30)
    
    # Growth calculation helper function
    def calculate_growth(model_class, field_name="created_at"):
        try:
            current_period = model_class.objects.filter(**{f"{field_name}__gte": last_month}).count()
            previous_period = model_class.objects.filter(
                **{f"{field_name}__lt": last_month, f"{field_name}__gte": last_month - timedelta(days=30)}
            ).count()
            
            if previous_period == 0:
                return 0 if current_period == 0 else 100
            growth = ((current_period - previous_period) / previous_period) * 100
            return round(growth, 1)
        except:
            return 0
    
    # Counts
    total_students = Student.objects.filter(is_active=True).count()
    total_teachers = Teacher.objects.filter(is_active=True).count()
    total_courses = Course.objects.filter(is_active=True).count()
    total_departments = Department.objects.filter(is_active=True).count()
    total_announcements = Announcement.objects.filter(is_published=True).count()
    total_events = Event.objects.filter(is_public=True).count()
    unread_messages = ContactMessage.objects.filter(is_read=False).count()
    total_testimonials = Testimonial.objects.filter(is_active=True).count()
    
    # Growth percentages
    student_growth = calculate_growth(Student, "enrollment_date")
    announcement_growth = calculate_growth(Announcement, "publish_date")
    event_growth = calculate_growth(Event, "created_at")
    message_growth = calculate_growth(ContactMessage, "created_at")
    
    # Get activity log data for chart
    activity_logs = ActivityLog.objects.order_by('timestamp')[:50]
    
    # Prepare chart data
    chart_labels = []
    student_data = []
    teacher_data = []
    course_data = []
    
    if activity_logs.exists():
        for log in activity_logs:
            chart_labels.append(log.timestamp.strftime('%b %d'))
            student_data.append(log.student_count)
            teacher_data.append(log.teacher_count)
            course_data.append(log.course_count)
    else:
        # If no activity logs, show current counts as starting point
        chart_labels = ['Now']
        student_data = [total_students]
        teacher_data = [total_teachers]
        course_data = [total_courses]
    
    # Get recent activity for the activity feed
    recent_activity = ActivityLog.objects.order_by('-timestamp')[:10]
    
    context = {
        # Core statistics
        "total_students": total_students,
        "total_teachers": total_teachers,
        "total_courses": total_courses,
        "total_departments": total_departments,
        "total_announcements": total_announcements,
        "total_events": total_events,
        "unread_messages": unread_messages,
        "total_testimonials": total_testimonials,
        
        # Growth percentages
        "student_growth": student_growth,
        "announcement_growth": announcement_growth,
        "event_growth": event_growth,
        "message_growth": message_growth,
        
        # Chart data (JSON encoded for JavaScript)
        "chart_labels": json.dumps(chart_labels),
        "student_data": json.dumps(student_data),
        "teacher_data": json.dumps(teacher_data),
        "course_data": json.dumps(course_data),
        
        # Recent activity
        "recent_activity": recent_activity,
        
        # Recent items
        "recent_students": Student.objects.filter(is_active=True).order_by('-enrollment_date')[:5],
        "recent_announcements": Announcement.objects.filter(is_published=True).order_by('-publish_date')[:5],
        "upcoming_events": Event.objects.filter(
            is_public=True,
            start_date__gte=timezone.now()
        ).order_by('start_date')[:5],
        "recent_messages": ContactMessage.objects.order_by('-created_at')[:5],
        
        # Department stats
        "departments_with_counts": Department.objects.filter(is_active=True).annotate(
            teacher_count=Count('teachers'),
            course_count=Count('courses')
        ),
        
        # User info
        "user": request.user,
    }
    return render(request, "dashboard/home.html", context)


def dashboard_login(request):
    #Login view for the dashboard
    if request.user.is_authenticated:
        return redirect('dashboard:dashboard_home')
    
    error = None
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            next_url = request.GET.get('next', 'dashboard:dashboard_home')
            return redirect(next_url)
        else:
            error = 'Invalid username or password'
    
    return render(request, 'dashboard/login.html', {'error': error})


def dashboard_logout(request):
    
    logout(request)
    return redirect('dashboard:dashboard_login')


@login_required
def global_search(request):
    #Global search endpoint for the dashboard
    query = request.GET.get('q', '').strip()
    
    if len(query) < 2:
        return JsonResponse({'results': {}})
    
    results = {}
    
    # Search Students
    students = Student.objects.filter(
        Q(first_name__icontains=query) |
        Q(last_name__icontains=query) |
        Q(email__icontains=query) |
        Q(student_id__icontains=query)
    )[:5]
    if students:
        results['students'] = [
            {
                'title': f"{s.first_name} {s.last_name}",
                'subtitle': f"ID: {s.student_id} | {s.email}",
                'url': reverse('dashboard:dashboard_student_edit', args=[s.pk])
            }
            for s in students
        ]
    
    # Search Teachers
    teachers = Teacher.objects.filter(
        Q(first_name__icontains=query) |
        Q(last_name__icontains=query) |
        Q(email__icontains=query)
    )[:5]
    if teachers:
        results['teachers'] = [
            {
                'title': f"{t.first_name} {t.last_name}",
                'subtitle': f"{t.department.name if t.department else 'No Department'} | {t.email}",
                'url': reverse('dashboard:dashboard_teacher_edit', args=[t.pk])
            }
            for t in teachers
        ]
    
    # Search Courses
    courses = Course.objects.filter(
        Q(name__icontains=query) |
        Q(code__icontains=query) |
        Q(description__icontains=query)
    )[:5]
    if courses:
        results['courses'] = [
            {
                'title': c.name,
                'subtitle': f"Code: {c.code} | {c.department.name if c.department else 'No Department'}",
                'url': reverse('dashboard:dashboard_course_edit', args=[c.pk])
            }
            for c in courses
        ]
    
    # Search Departments
    departments = Department.objects.filter(
        Q(name__icontains=query) |
        Q(description__icontains=query)
    )[:5]
    if departments:
        results['departments'] = [
            {
                'title': d.name,
                'subtitle': d.description[:50] + '...' if d.description and len(d.description) > 50 else (d.description or ''),
                'url': reverse('dashboard:dashboard_department_edit', args=[d.pk])
            }
            for d in departments
        ]
    
    # Search Announcements
    announcements = Announcement.objects.filter(
        Q(title__icontains=query) |
        Q(content__icontains=query)
    )[:5]
    if announcements:
        results['announcements'] = [
            {
                'title': a.title,
                'subtitle': f"Priority: {a.priority} | {'Published' if a.is_published else 'Draft'}",
                'url': reverse('dashboard:dashboard_announcement_edit', args=[a.pk])
            }
            for a in announcements
        ]
    
    # Search Events
    events = Event.objects.filter(
        Q(title__icontains=query) |
        Q(description__icontains=query) |
        Q(location__icontains=query)
    )[:5]
    if events:
        results['events'] = [
            {
                'title': e.title,
                'subtitle': f"{e.event_type} | {e.location or 'No location'}",
                'url': reverse('dashboard:dashboard_event_edit', args=[e.pk])
            }
            for e in events
        ]
    
    # Search Messages
    messages = ContactMessage.objects.filter(
        Q(name__icontains=query) |
        Q(email__icontains=query) |
        Q(subject__icontains=query) |
        Q(message__icontains=query)
    )[:5]
    if messages:
        results['messages'] = [
            {
                'title': m.subject or 'No Subject',
                'subtitle': f"From: {m.name} | {'Read' if m.is_read else 'Unread'}",
                'url': reverse('dashboard:dashboard_contactmessage_edit', args=[m.pk])
            }
            for m in messages
        ]
    
    return JsonResponse({'results': results})
