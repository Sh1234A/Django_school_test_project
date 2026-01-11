from school.models import ContactMessage
from dashboard.forms import ContactMessageForm
from dashboard.generic.views import BaseListView, BaseCreateView, BaseUpdateView, BaseDeleteView


class ContactMessageListView(BaseListView):
    model = ContactMessage
    search_fields = ('name', 'email', 'subject', 'message')
    order_fields = ('-created_at',)
    table_columns = [
        {'label': 'Name', 'field': 'name', 'type': 'text'},
        {'label': 'Email', 'field': 'email', 'type': 'text'},
        {'label': 'Subject', 'field': 'subject', 'type': 'text'},
        {'label': 'Read', 'field': 'is_read', 'type': 'boolean'},
        {'label': 'Date', 'field': 'created_at', 'type': 'datetime'},
    ]


class ContactMessageCreateView(BaseCreateView):
    model = ContactMessage
    form_class = ContactMessageForm


class ContactMessageUpdateView(BaseUpdateView):
    model = ContactMessage
    form_class = ContactMessageForm


class ContactMessageDeleteView(BaseDeleteView):
    model = ContactMessage
