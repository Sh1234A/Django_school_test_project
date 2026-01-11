#!/usr/bin/env python3
import os
import sys
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'school_config.settings')
django.setup()

from django.utils import timezone
from datetime import timedelta
from school.models import (
    HeroSection, Department, Teacher, Course, Student,
    Announcement, Event, SchoolInfo, Testimonial
)

def populate():
    print("Creating sample data...")
    
    # Create School Info
    school_info, _ = SchoolInfo.objects.get_or_create(
        pk=1,
        defaults={
            'name': 'Excellence Academy',
            'tagline': 'Nurturing Excellence, Building Futures',
            'about': 'Excellence Academy was founded in 2000 with a vision to provide world-class education that nurtures both academic excellence and character development. Over the years, we have grown into a leading institution known for our innovative teaching methods and holistic approach to education. Our dedicated faculty, state-of-the-art facilities, and comprehensive curriculum ensure that every student receives the best possible education.',
            'address': '123 Education Street, Academic City, AC 12345',
            'phone': '+1 (555) 123-4567',
            'email': 'info@excellenceacademy.edu',
            'website': 'https://excellenceacademy.edu',
            'founded_year': 2000,
        }
    )
    print(f"Created School Info: {school_info.name}")
    
    # Create Hero Section
    hero, _ = HeroSection.objects.get_or_create(
        pk=1,
        defaults={
            'title': 'Empowering Minds, Shaping Futures',
            'subtitle': 'Excellence Academy provides world-class education with a focus on innovation, creativity, and character development. Join us to unlock your full potential.',
            'primary_button_text': 'Apply Now',
            'secondary_button_text': 'Learn More',
            'is_active': True,
        }
    )
    print(f"Created Hero Section: {hero.title}")
    
    # Create Departments
    departments_data = [
        {'name': 'Science & Technology', 'description': 'Cutting-edge programs in physics, chemistry, biology, and computer science. Our science department is equipped with modern laboratories and research facilities.', 'icon': 'fa-flask'},
        {'name': 'Mathematics', 'description': 'Comprehensive mathematics education from basic arithmetic to advanced calculus and statistics. Build strong analytical and problem-solving skills.', 'icon': 'fa-calculator'},
        {'name': 'Arts & Humanities', 'description': 'Creative programs in literature, history, philosophy, and visual arts. Develop critical thinking and cultural awareness.', 'icon': 'fa-palette'},
        {'name': 'Business Studies', 'description': 'Practical business education covering economics, accounting, marketing, and entrepreneurship. Prepare for the corporate world.', 'icon': 'fa-chart-line'},
        {'name': 'Languages', 'description': 'Master multiple languages including English, French, Spanish, and Mandarin. Enhance your global communication skills.', 'icon': 'fa-language'},
        {'name': 'Physical Education', 'description': 'Comprehensive sports and fitness programs. Develop physical fitness, teamwork, and sportsmanship.', 'icon': 'fa-running'},
    ]
    
    departments = []
    for dept_data in departments_data:
        dept, _ = Department.objects.get_or_create(
            name=dept_data['name'],
            defaults={
                'description': dept_data['description'],
                'icon': dept_data['icon'],
                'is_active': True,
            }
        )
        departments.append(dept)
        print(f"Created Department: {dept.name}")
    
    # Create Teachers
    teachers_data = [
        {'first_name': 'John', 'last_name': 'Davis', 'email': 'john.davis@school.edu', 'qualification': 'Ph.D. in Physics', 'department': 0, 'bio': 'Dr. John Davis has over 15 years of experience in teaching physics. He specializes in quantum mechanics and has published numerous research papers.'},
        {'first_name': 'Sarah', 'last_name': 'Miller', 'email': 'sarah.miller@school.edu', 'qualification': 'M.A. in Literature', 'department': 2, 'bio': 'Prof. Sarah Miller is a renowned author and literature expert. She brings stories to life with her engaging teaching style.'},
        {'first_name': 'Robert', 'last_name': 'Johnson', 'email': 'robert.johnson@school.edu', 'qualification': 'Ph.D. in Mathematics', 'department': 1, 'bio': 'Dr. Robert Johnson makes complex mathematical concepts simple and accessible. He has won multiple teaching excellence awards.'},
        {'first_name': 'Emily', 'last_name': 'Wilson', 'email': 'emily.wilson@school.edu', 'qualification': 'MBA, Business Administration', 'department': 3, 'bio': 'Ms. Emily Wilson brings real-world business experience to the classroom. She has worked with Fortune 500 companies.'},
        {'first_name': 'Michael', 'last_name': 'Brown', 'email': 'michael.brown@school.edu', 'qualification': 'M.Sc. in Computer Science', 'department': 0, 'bio': 'Mr. Michael Brown is a software engineer turned educator. He teaches programming and web development.'},
        {'first_name': 'Jennifer', 'last_name': 'Taylor', 'email': 'jennifer.taylor@school.edu', 'qualification': 'M.A. in French Literature', 'department': 4, 'bio': 'Ms. Jennifer Taylor is fluent in five languages and passionate about language education.'},
        {'first_name': 'David', 'last_name': 'Anderson', 'email': 'david.anderson@school.edu', 'qualification': 'B.Sc. in Sports Science', 'department': 5, 'bio': 'Coach David Anderson is a former professional athlete who now dedicates his life to training young athletes.'},
        {'first_name': 'Lisa', 'last_name': 'Martinez', 'email': 'lisa.martinez@school.edu', 'qualification': 'Ph.D. in Chemistry', 'department': 0, 'bio': 'Dr. Lisa Martinez conducts cutting-edge research in organic chemistry while inspiring the next generation of scientists.'},
    ]
    
    teachers = []
    for t_data in teachers_data:
        teacher, _ = Teacher.objects.get_or_create(
            email=t_data['email'],
            defaults={
                'first_name': t_data['first_name'],
                'last_name': t_data['last_name'],
                'qualification': t_data['qualification'],
                'department': departments[t_data['department']],
                'bio': t_data['bio'],
                'is_active': True,
            }
        )
        teachers.append(teacher)
        print(f"Created Teacher: {teacher.full_name}")
    
    # Create Courses
    courses_data = [
        {'name': 'Introduction to Physics', 'code': 'PHY101', 'description': 'Fundamental concepts of physics including mechanics, thermodynamics, and waves. Perfect for beginners.', 'department': 0, 'teacher': 0, 'level': 'beginner', 'credits': 3},
        {'name': 'Advanced Physics', 'code': 'PHY301', 'description': 'Advanced topics in physics including quantum mechanics, relativity, and particle physics.', 'department': 0, 'teacher': 0, 'level': 'advanced', 'credits': 4},
        {'name': 'Computer Science Fundamentals', 'code': 'CS101', 'description': 'Introduction to programming, algorithms, and data structures using Python.', 'department': 0, 'teacher': 4, 'level': 'beginner', 'credits': 4},
        {'name': 'Web Development', 'code': 'CS201', 'description': 'Learn to build modern websites using HTML, CSS, JavaScript, and popular frameworks.', 'department': 0, 'teacher': 4, 'level': 'intermediate', 'credits': 3},
        {'name': 'Calculus I', 'code': 'MATH101', 'description': 'Introduction to differential and integral calculus. Essential for science and engineering students.', 'department': 1, 'teacher': 2, 'level': 'beginner', 'credits': 4},
        {'name': 'Statistics & Probability', 'code': 'MATH201', 'description': 'Learn statistical methods and probability theory for data analysis.', 'department': 1, 'teacher': 2, 'level': 'intermediate', 'credits': 3},
        {'name': 'English Literature', 'code': 'ENG101', 'description': 'Explore classic and contemporary English literature from around the world.', 'department': 2, 'teacher': 1, 'level': 'beginner', 'credits': 3},
        {'name': 'Creative Writing', 'code': 'ENG201', 'description': 'Develop your creative writing skills through poetry, short stories, and essays.', 'department': 2, 'teacher': 1, 'level': 'intermediate', 'credits': 3},
        {'name': 'Business Fundamentals', 'code': 'BUS101', 'description': 'Introduction to business concepts including marketing, finance, and management.', 'department': 3, 'teacher': 3, 'level': 'beginner', 'credits': 3},
        {'name': 'Entrepreneurship', 'code': 'BUS301', 'description': 'Learn to start and grow your own business. Covers business planning, funding, and scaling.', 'department': 3, 'teacher': 3, 'level': 'advanced', 'credits': 4},
        {'name': 'French for Beginners', 'code': 'FRE101', 'description': 'Start your journey to fluency in French. Learn basic vocabulary, grammar, and conversation.', 'department': 4, 'teacher': 5, 'level': 'beginner', 'credits': 3},
        {'name': 'Chemistry Basics', 'code': 'CHE101', 'description': 'Introduction to chemistry covering atomic structure, chemical bonding, and reactions.', 'department': 0, 'teacher': 7, 'level': 'beginner', 'credits': 3},
    ]
    
    courses = []
    for c_data in courses_data:
        course, _ = Course.objects.get_or_create(
            code=c_data['code'],
            defaults={
                'name': c_data['name'],
                'description': c_data['description'],
                'department': departments[c_data['department']],
                'teacher': teachers[c_data['teacher']],
                'level': c_data['level'],
                'credits': c_data['credits'],
                'is_active': True,
            }
        )
        courses.append(course)
        print(f"Created Course: {course.name}")
    
    # Create Students
    students_data = [
        {'student_id': 'STU001', 'first_name': 'Alex', 'last_name': 'Thompson', 'email': 'alex.thompson@student.edu', 'sex': 'M'},
        {'student_id': 'STU002', 'first_name': 'Emma', 'last_name': 'Garcia', 'email': 'emma.garcia@student.edu', 'sex': 'F'},
        {'student_id': 'STU003', 'first_name': 'James', 'last_name': 'Wilson', 'email': 'james.wilson@student.edu', 'sex': 'M'},
        {'student_id': 'STU004', 'first_name': 'Sophia', 'last_name': 'Lee', 'email': 'sophia.lee@student.edu', 'sex': 'F'},
        {'student_id': 'STU005', 'first_name': 'Daniel', 'last_name': 'Martinez', 'email': 'daniel.martinez@student.edu', 'sex': 'M'},
    ]
    
    for s_data in students_data:
        student, _ = Student.objects.get_or_create(
            student_id=s_data['student_id'],
            defaults={
                'first_name': s_data['first_name'],
                'last_name': s_data['last_name'],
                'email': s_data['email'],
                'sex': s_data['sex'],
                'is_active': True,
            }
        )
        print(f"Created Student: {student.full_name}")
    
    # Create Announcements
    announcements_data = [
        {'title': 'Welcome to the New Academic Year', 'content': 'We are excited to welcome all students and staff to the new academic year. This year promises to be filled with learning, growth, and exciting opportunities. We have many new programs and facilities to enhance your educational experience.', 'priority': 'high', 'author': 'Principal'},
        {'title': 'Registration Open for Spring 2025', 'content': 'Course registration for the Spring 2025 semester is now open. Students are encouraged to meet with their academic advisors and register early to secure their preferred courses. Registration closes on January 15th.', 'priority': 'urgent', 'author': 'Registrar Office'},
        {'title': 'New Library Resources Available', 'content': 'The school library has added over 1,000 new books and digital resources. Students now have access to expanded online databases and e-book collections. Visit the library to explore these new resources.', 'priority': 'medium', 'author': 'Library'},
        {'title': 'Sports Day Announcement', 'content': 'Annual Sports Day will be held on February 15th. All students are encouraged to participate in various athletic events. Registration for events is now open at the PE department.', 'priority': 'medium', 'author': 'Sports Department'},
    ]
    
    for a_data in announcements_data:
        announcement, _ = Announcement.objects.get_or_create(
            title=a_data['title'],
            defaults={
                'content': a_data['content'],
                'priority': a_data['priority'],
                'author': a_data['author'],
                'is_published': True,
            }
        )
        print(f"Created Announcement: {announcement.title}")
    
    # Create Events
    now = timezone.now()
    events_data = [
        {'title': 'Winter Break', 'description': 'School will be closed for winter break. Classes resume on January 6th. Wishing everyone a happy and safe holiday season!', 'event_type': 'holiday', 'start_date': now + timedelta(days=2), 'location': 'Campus Wide'},
        {'title': 'Spring Semester Begins', 'description': 'First day of classes for the Spring 2025 semester. Welcome back students!', 'event_type': 'academic', 'start_date': now + timedelta(days=23), 'location': 'All Classrooms'},
        {'title': 'Science Fair 2025', 'description': 'Annual science fair showcasing student projects and innovations. Parents and community members are welcome to attend.', 'event_type': 'academic', 'start_date': now + timedelta(days=45), 'location': 'Main Auditorium'},
        {'title': 'Basketball Championship', 'description': 'Inter-school basketball championship finals. Come support our team!', 'event_type': 'sports', 'start_date': now + timedelta(days=30), 'location': 'Sports Complex'},
        {'title': 'Parent-Teacher Conference', 'description': 'Quarterly parent-teacher meeting to discuss student progress and academic planning.', 'event_type': 'meeting', 'start_date': now + timedelta(days=60), 'location': 'Conference Hall'},
        {'title': 'Cultural Festival', 'description': 'Annual cultural festival celebrating diversity with performances, food, and exhibitions from around the world.', 'event_type': 'cultural', 'start_date': now + timedelta(days=75), 'location': 'School Grounds'},
    ]
    
    for e_data in events_data:
        event, _ = Event.objects.get_or_create(
            title=e_data['title'],
            defaults={
                'description': e_data['description'],
                'event_type': e_data['event_type'],
                'start_date': e_data['start_date'],
                'location': e_data['location'],
                'is_public': True,
            }
        )
        print(f"Created Event: {event.title}")
    
    # Create Testimonials
    testimonials_data = [
        {'name': 'Alex Thompson', 'role': 'Student, Grade 12', 'content': 'Excellence Academy has transformed my academic journey. The teachers are incredibly supportive and the facilities are world-class. I feel well-prepared for university.', 'rating': 5},
        {'name': 'Maria Garcia', 'role': 'Parent', 'content': "As a parent, I couldn't be happier with the education my children are receiving. The school truly cares about each student's success and personal development.", 'rating': 5},
        {'name': 'James Wilson', 'role': 'Alumni, Class of 2023', 'content': 'The foundation I built at Excellence Academy prepared me well for university. The critical thinking skills and work ethic I developed here continue to serve me well.', 'rating': 5},
        {'name': 'Dr. Patricia Chen', 'role': 'Parent & Community Member', 'content': 'The dedication of the faculty and the comprehensive curriculum make Excellence Academy stand out. My children have thrived here both academically and personally.', 'rating': 5},
    ]
    
    for t_data in testimonials_data:
        testimonial, _ = Testimonial.objects.get_or_create(
            name=t_data['name'],
            defaults={
                'role': t_data['role'],
                'content': t_data['content'],
                'rating': t_data['rating'],
                'is_active': True,
            }
        )
        print(f"Created Testimonial: {testimonial.name}")
    
    print("\nSample data created successfully!")
    print(f"Total Departments: {Department.objects.count()}")
    print(f"Total Teachers: {Teacher.objects.count()}")
    print(f"Total Courses: {Course.objects.count()}")
    print(f"Total Students: {Student.objects.count()}")
    print(f"Total Announcements: {Announcement.objects.count()}")
    print(f"Total Events: {Event.objects.count()}")
    print(f"Total Testimonials: {Testimonial.objects.count()}")

if __name__ == '__main__':
    populate()
