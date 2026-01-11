from school.models import Student
from dashboard.forms import StudentForm
from dashboard.generic.views import BaseListView, BaseCreateView, BaseUpdateView, BaseDeleteView


class StudentListView(BaseListView):
    model = Student
    search_fields = ('student_id', 'first_name', 'last_name', 'email')
    order_fields = ('-enrollment_date',)
    table_columns = [
        {'label': 'Student ID', 'field': 'student_id', 'type': 'text'},
        {'label': 'Name', 'field': 'full_name', 'type': 'text'},
        {'label': 'Email', 'field': 'email', 'type': 'text'},
        {'label': 'Phone', 'field': 'phone', 'type': 'text'},
        {'label': 'Active', 'field': 'is_active', 'type': 'boolean'},
        {'label': 'Enrolled', 'field': 'enrollment_date', 'type': 'date'},
    ]


class StudentCreateView(BaseCreateView):
    model = Student
    form_class = StudentForm


class StudentUpdateView(BaseUpdateView):
    model = Student
    form_class = StudentForm


class StudentDeleteView(BaseDeleteView):
    model = Student
