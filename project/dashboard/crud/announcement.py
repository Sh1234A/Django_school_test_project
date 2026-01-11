from school.models import Announcement
from dashboard.forms import AnnouncementForm
from dashboard.generic.views import BaseListView, BaseCreateView, BaseUpdateView, BaseDeleteView


class AnnouncementListView(BaseListView):
    model = Announcement
    search_fields = ('title', 'content', 'author')
    order_fields = ('-publish_date',)
    table_columns = [
        {'label': 'Title', 'field': 'title', 'type': 'text'},
        {'label': 'Author', 'field': 'author', 'type': 'text'},
        {'label': 'Priority', 'field': 'priority', 'type': 'text'},
        {'label': 'Published', 'field': 'is_published', 'type': 'boolean'},
        {'label': 'Date', 'field': 'publish_date', 'type': 'datetime'},
    ]


class AnnouncementCreateView(BaseCreateView):
    model = Announcement
    form_class = AnnouncementForm


class AnnouncementUpdateView(BaseUpdateView):
    model = Announcement
    form_class = AnnouncementForm


class AnnouncementDeleteView(BaseDeleteView):
    model = Announcement
