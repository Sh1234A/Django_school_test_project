from django.urls import path

from dashboard.views import dashboard_home, dashboard_login, dashboard_logout, global_search
from .crud.student import StudentListView, StudentCreateView, StudentUpdateView, StudentDeleteView
from .crud.teacher import TeacherListView, TeacherCreateView, TeacherUpdateView, TeacherDeleteView
from .crud.course import CourseListView, CourseCreateView, CourseUpdateView, CourseDeleteView
from .crud.department import DepartmentListView, DepartmentCreateView, DepartmentUpdateView, DepartmentDeleteView
from .crud.announcement import AnnouncementListView, AnnouncementCreateView, AnnouncementUpdateView, AnnouncementDeleteView
from .crud.event import EventListView, EventCreateView, EventUpdateView, EventDeleteView
from .crud.contact_message import ContactMessageListView, ContactMessageCreateView, ContactMessageUpdateView, ContactMessageDeleteView
from .crud.hero_section import HeroSectionListView, HeroSectionCreateView, HeroSectionUpdateView, HeroSectionDeleteView
from .crud.school_info import SchoolInfoListView, SchoolInfoCreateView, SchoolInfoUpdateView, SchoolInfoDeleteView
from .crud.testimonial import TestimonialListView, TestimonialCreateView, TestimonialUpdateView, TestimonialDeleteView

app_name = "dashboard"

urlpatterns = [
    # Dashboard home
    path("", dashboard_home, name="dashboard_home"),
    
    # Login/Logout
    path("login/", dashboard_login, name="dashboard_login"),
    path("logout/", dashboard_logout, name="dashboard_logout"),
    
    # Global Search
    path("search/", global_search, name="global_search"),
    
    # Students CRUD
    path('students/', StudentListView.as_view(), name='dashboard_student_list'),
    path('students/add/', StudentCreateView.as_view(), name='dashboard_student_add'),
    path('students/<int:pk>/edit/', StudentUpdateView.as_view(), name='dashboard_student_edit'),
    path('students/<int:pk>/delete/', StudentDeleteView.as_view(), name='dashboard_student_delete'),
    
    # Teachers CRUD
    path('teachers/', TeacherListView.as_view(), name='dashboard_teacher_list'),
    path('teachers/add/', TeacherCreateView.as_view(), name='dashboard_teacher_add'),
    path('teachers/<int:pk>/edit/', TeacherUpdateView.as_view(), name='dashboard_teacher_edit'),
    path('teachers/<int:pk>/delete/', TeacherDeleteView.as_view(), name='dashboard_teacher_delete'),
    
    # Courses CRUD
    path('courses/', CourseListView.as_view(), name='dashboard_course_list'),
    path('courses/add/', CourseCreateView.as_view(), name='dashboard_course_add'),
    path('courses/<int:pk>/edit/', CourseUpdateView.as_view(), name='dashboard_course_edit'),
    path('courses/<int:pk>/delete/', CourseDeleteView.as_view(), name='dashboard_course_delete'),
    
    # Departments CRUD
    path('departments/', DepartmentListView.as_view(), name='dashboard_department_list'),
    path('departments/add/', DepartmentCreateView.as_view(), name='dashboard_department_add'),
    path('departments/<int:pk>/edit/', DepartmentUpdateView.as_view(), name='dashboard_department_edit'),
    path('departments/<int:pk>/delete/', DepartmentDeleteView.as_view(), name='dashboard_department_delete'),
    
    # Announcements CRUD
    path('announcements/', AnnouncementListView.as_view(), name='dashboard_announcement_list'),
    path('announcements/add/', AnnouncementCreateView.as_view(), name='dashboard_announcement_add'),
    path('announcements/<int:pk>/edit/', AnnouncementUpdateView.as_view(), name='dashboard_announcement_edit'),
    path('announcements/<int:pk>/delete/', AnnouncementDeleteView.as_view(), name='dashboard_announcement_delete'),
    
    # Events CRUD
    path('events/', EventListView.as_view(), name='dashboard_event_list'),
    path('events/add/', EventCreateView.as_view(), name='dashboard_event_add'),
    path('events/<int:pk>/edit/', EventUpdateView.as_view(), name='dashboard_event_edit'),
    path('events/<int:pk>/delete/', EventDeleteView.as_view(), name='dashboard_event_delete'),
    
    # Contact Messages CRUD
    path('messages/', ContactMessageListView.as_view(), name='dashboard_contactmessage_list'),
    path('messages/add/', ContactMessageCreateView.as_view(), name='dashboard_contactmessage_add'),
    path('messages/<int:pk>/edit/', ContactMessageUpdateView.as_view(), name='dashboard_contactmessage_edit'),
    path('messages/<int:pk>/delete/', ContactMessageDeleteView.as_view(), name='dashboard_contactmessage_delete'),
    
    # Hero Sections CRUD
    path('hero-sections/', HeroSectionListView.as_view(), name='dashboard_herosection_list'),
    path('hero-sections/add/', HeroSectionCreateView.as_view(), name='dashboard_herosection_add'),
    path('hero-sections/<int:pk>/edit/', HeroSectionUpdateView.as_view(), name='dashboard_herosection_edit'),
    path('hero-sections/<int:pk>/delete/', HeroSectionDeleteView.as_view(), name='dashboard_herosection_delete'),
    
    # School Info CRUD
    path('school-info/', SchoolInfoListView.as_view(), name='dashboard_schoolinfo_list'),
    path('school-info/add/', SchoolInfoCreateView.as_view(), name='dashboard_schoolinfo_add'),
    path('school-info/<int:pk>/edit/', SchoolInfoUpdateView.as_view(), name='dashboard_schoolinfo_edit'),
    path('school-info/<int:pk>/delete/', SchoolInfoDeleteView.as_view(), name='dashboard_schoolinfo_delete'),
    
    # Testimonials CRUD
    path('testimonials/', TestimonialListView.as_view(), name='dashboard_testimonial_list'),
    path('testimonials/add/', TestimonialCreateView.as_view(), name='dashboard_testimonial_add'),
    path('testimonials/<int:pk>/edit/', TestimonialUpdateView.as_view(), name='dashboard_testimonial_edit'),
    path('testimonials/<int:pk>/delete/', TestimonialDeleteView.as_view(), name='dashboard_testimonial_delete'),
]
