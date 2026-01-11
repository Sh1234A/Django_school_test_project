from school.models import Event
from dashboard.forms import EventForm
from dashboard.generic.views import BaseListView, BaseCreateView, BaseUpdateView, BaseDeleteView


class EventListView(BaseListView):
    model = Event
    search_fields = ('title', 'description', 'location')
    order_fields = ('start_date',)
    table_columns = [
        {'label': 'Title', 'field': 'title', 'type': 'text'},
        {'label': 'Type', 'field': 'event_type', 'type': 'text'},
        {'label': 'Location', 'field': 'location', 'type': 'text'},
        {'label': 'Start Date', 'field': 'start_date', 'type': 'datetime'},
        {'label': 'Public', 'field': 'is_public', 'type': 'boolean'},
    ]


class EventCreateView(BaseCreateView):
    model = Event
    form_class = EventForm


class EventUpdateView(BaseUpdateView):
    model = Event
    form_class = EventForm


class EventDeleteView(BaseDeleteView):
    model = Event
