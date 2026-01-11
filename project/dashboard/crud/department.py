from school.models import Department
from dashboard.forms import DepartmentForm
from dashboard.generic.views import BaseListView, BaseCreateView, BaseUpdateView, BaseDeleteView


class DepartmentListView(BaseListView):
    model = Department
    search_fields = ('name', 'description', 'head_of_department')
    order_fields = ('name',)
    table_columns = [
        {'label': 'Name', 'field': 'name', 'type': 'text'},
        {'label': 'Head of Department', 'field': 'head_of_department', 'type': 'text'},
        {'label': 'Icon', 'field': 'icon', 'type': 'text'},
        {'label': 'Active', 'field': 'is_active', 'type': 'boolean'},
        {'label': 'Created', 'field': 'created_at', 'type': 'datetime'},
    ]


class DepartmentCreateView(BaseCreateView):
    model = Department
    form_class = DepartmentForm


class DepartmentUpdateView(BaseUpdateView):
    model = Department
    form_class = DepartmentForm


class DepartmentDeleteView(BaseDeleteView):
    model = Department
