from school.models import SchoolInfo
from dashboard.forms import SchoolInfoForm
from dashboard.generic.views import BaseListView, BaseCreateView, BaseUpdateView, BaseDeleteView


class SchoolInfoListView(BaseListView):
    model = SchoolInfo
    search_fields = ('name', 'tagline', 'email')
    order_fields = ('-id',)
    table_columns = [
        {'label': 'Logo', 'field': 'logo', 'type': 'image'},
        {'label': 'Name', 'field': 'name', 'type': 'text'},
        {'label': 'Tagline', 'field': 'tagline', 'type': 'text'},
        {'label': 'Email', 'field': 'email', 'type': 'text'},
        {'label': 'Phone', 'field': 'phone', 'type': 'text'},
    ]


class SchoolInfoCreateView(BaseCreateView):
    model = SchoolInfo
    form_class = SchoolInfoForm


class SchoolInfoUpdateView(BaseUpdateView):
    model = SchoolInfo
    form_class = SchoolInfoForm


class SchoolInfoDeleteView(BaseDeleteView):
    model = SchoolInfo
