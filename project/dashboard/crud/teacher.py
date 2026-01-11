from school.models import Teacher
from dashboard.forms import TeacherForm
from dashboard.generic.views import BaseListView, BaseCreateView, BaseUpdateView, BaseDeleteView


class TeacherListView(BaseListView):
    model = Teacher
    search_fields = ('first_name', 'last_name', 'email', 'qualification')
    order_fields = ('first_name', 'last_name')
    table_columns = [
        {'label': 'Photo', 'field': 'photo', 'type': 'image'},
        {'label': 'Name', 'field': 'full_name', 'type': 'text'},
        {'label': 'Email', 'field': 'email', 'type': 'text'},
        {'label': 'Department', 'field': 'department', 'type': 'text'},
        {'label': 'Qualification', 'field': 'qualification', 'type': 'text'},
        {'label': 'Active', 'field': 'is_active', 'type': 'boolean'},
    ]


class TeacherCreateView(BaseCreateView):
    model = Teacher
    form_class = TeacherForm


class TeacherUpdateView(BaseUpdateView):
    model = Teacher
    form_class = TeacherForm


class TeacherDeleteView(BaseDeleteView):
    model = Teacher
