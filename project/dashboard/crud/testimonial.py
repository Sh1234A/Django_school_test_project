from school.models import Testimonial
from dashboard.forms import TestimonialForm
from dashboard.generic.views import BaseListView, BaseCreateView, BaseUpdateView, BaseDeleteView


class TestimonialListView(BaseListView):
    model = Testimonial
    search_fields = ('name', 'role', 'content')
    order_fields = ('-created_at',)
    table_columns = [
        {'label': 'Photo', 'field': 'photo', 'type': 'image'},
        {'label': 'Name', 'field': 'name', 'type': 'text'},
        {'label': 'Role', 'field': 'role', 'type': 'text'},
        {'label': 'Rating', 'field': 'rating', 'type': 'text'},
        {'label': 'Active', 'field': 'is_active', 'type': 'boolean'},
        {'label': 'Date', 'field': 'created_at', 'type': 'datetime'},
    ]


class TestimonialCreateView(BaseCreateView):
    model = Testimonial
    form_class = TestimonialForm


class TestimonialUpdateView(BaseUpdateView):
    model = Testimonial
    form_class = TestimonialForm


class TestimonialDeleteView(BaseDeleteView):
    model = Testimonial
