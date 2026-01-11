from school.models import HeroSection
from dashboard.forms import HeroSectionForm
from dashboard.generic.views import BaseListView, BaseCreateView, BaseUpdateView, BaseDeleteView


class HeroSectionListView(BaseListView):
    model = HeroSection
    search_fields = ('title', 'subtitle')
    order_fields = ('-id',)
    table_columns = [
        {'label': 'Image', 'field': 'hero_image', 'type': 'image'},
        {'label': 'Title', 'field': 'title', 'type': 'text'},
        {'label': 'Subtitle', 'field': 'subtitle', 'type': 'text'},
        {'label': 'Active', 'field': 'is_active', 'type': 'boolean'},
    ]


class HeroSectionCreateView(BaseCreateView):
    model = HeroSection
    form_class = HeroSectionForm


class HeroSectionUpdateView(BaseUpdateView):
    model = HeroSection
    form_class = HeroSectionForm


class HeroSectionDeleteView(BaseDeleteView):
    model = HeroSection
