from school.models import Course
from dashboard.forms import CourseForm
from dashboard.generic.views import BaseListView, BaseCreateView, BaseUpdateView, BaseDeleteView


class CourseListView(BaseListView):
    model = Course
    search_fields = ('name', 'code', 'description')
    order_fields = ('code',)
    table_columns = [
        {'label': 'Code', 'field': 'code', 'type': 'text'},
        {'label': 'Name', 'field': 'name', 'type': 'text'},
        {'label': 'Department', 'field': 'department', 'type': 'text'},
        {'label': 'Teacher', 'field': 'teacher', 'type': 'text'},
        {'label': 'Level', 'field': 'level', 'type': 'text'},
        {'label': 'Credits', 'field': 'credits', 'type': 'text'},
        {'label': 'Active', 'field': 'is_active', 'type': 'boolean'},
    ]


class CourseCreateView(BaseCreateView):
    model = Course
    form_class = CourseForm


class CourseUpdateView(BaseUpdateView):
    model = Course
    form_class = CourseForm


class CourseDeleteView(BaseDeleteView):
    model = Course
