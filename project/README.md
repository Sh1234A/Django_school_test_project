# Excellence Academy - School Management System

A dynamic Django-based school management system with a modern, responsive interface and comprehensive REST API.

## Features

### Frontend
- **Modern UI**: Beautiful, responsive design using TailwindCSS
- **Dynamic Content**: All content is managed through the admin panel
- **Multiple Pages**: Home, About, Courses, Teachers, Events, Announcements, Contact

### Backend
- **Django Admin**: Full-featured admin panel for content management
- **REST API**: Complete CRUD API with Swagger documentation
- **Dynamic Models**: All content is database-driven

### API Endpoints
- `/api/departments/` - Department management
- `/api/teachers/` - Teacher profiles
- `/api/courses/` - Course catalog
- `/api/students/` - Student records
- `/api/announcements/` - School announcements
- `/api/events/` - School events calendar
- `/api/testimonials/` - Testimonials
- `/api/hero-sections/` - Homepage hero sections
- `/api/school-info/` - School information
- `/api/contact-messages/` - Contact form submissions

## Installation

### Prerequisites
- Python 3.8+
- pip

### Setup

1. **Clone or extract the project**
   ```bash
   cd school_project
   ```

2. **Create a virtual environment (recommended)**
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install django djangorestframework drf-spectacular
   ```

4. **Run migrations**
   ```bash
   python manage.py migrate
   ```

5. **Create a superuser**
   ```bash
   python manage.py createsuperuser
   ```

6. **Populate sample data (optional)**
   ```bash
   python populate_data.py
   ```

7. **Run the development server**
   ```bash
   python manage.py runserver
   ```

8. **Access the application**
   - Website: http://localhost:8000/
   - Admin Panel: http://localhost:8000/admin/
   - API Documentation: http://localhost:8000/api/docs/

## Project Structure

```
school_project/
├── school_config/          # Project configuration
│   ├── settings.py         # Django settings
│   ├── urls.py             # Main URL configuration
│   └── wsgi.py             # WSGI configuration
├── school/                 # Main application
│   ├── api/                # REST API
│   │   ├── serializers.py  # API serializers
│   │   ├── views.py        # API viewsets
│   │   └── urls.py         # API routes
│   ├── models.py           # Database models
│   ├── views.py            # Frontend views
│   ├── admin.py            # Admin configuration
│   └── urls.py             # App routes
├── templates/              # HTML templates
│   ├── base.html           # Base template
│   ├── pages/              # Page templates
│   └── partials/           # Reusable components
├── static/                 # Static files
├── populate_data.py        # Sample data script
└── manage.py               # Django management script
```

## Models

| Model | Description |
|-------|-------------|
| **Department** | Academic departments |
| **Teacher** | Teacher profiles with qualifications |
| **Course** | Course catalog with levels and credits |
| **Student** | Student records |
| **Announcement** | School announcements with priority |
| **Event** | School calendar events |
| **Testimonial** | Student/parent testimonials |
| **HeroSection** | Homepage hero content |
| **SchoolInfo** | School contact and about info |
| **ContactMessage** | Contact form submissions |

## Admin Credentials (if using sample data)

- **Username**: admin
- **Password**: admin123


### Example API Usage

```bash
# Get all courses
curl http://localhost:8000/api/courses/

# Get all teachers
curl http://localhost:8000/api/teachers/

# Get upcoming events
curl http://localhost:8000/api/events/upcoming/

# Get urgent announcements
curl http://localhost:8000/api/announcements/urgent/
```

## Customization

### Changing School Information
1. Log in to the admin panel
2. Navigate to "School Information"
3. Update the school name, tagline, contact details, etc.

### Adding Content
All content can be managed through the Django admin panel:
- Add/edit departments
- Manage teachers and courses
- Create announcements and events
- Update testimonials

## Production Deployment

For production deployment:

1. Set `DEBUG = False` in settings.py
2. Configure a proper `SECRET_KEY`
3. Set up a production database (PostgreSQL recommended)
4. Configure static file serving
5. Use a production WSGI server (Gunicorn, uWSGI)
6. Set up HTTPS with a reverse proxy (Nginx)
