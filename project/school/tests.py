from django.test import TestCase

import shutil
import tempfile
from datetime import datetime, timezone as dt_timezone
from unittest.mock import patch

from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import TestCase, override_settings
from django.urls import reverse

from rest_framework.test import APIClient

from .models import Event


# Use a temporary media directory for ImageField uploads during tests
TEST_MEDIA_ROOT = tempfile.mkdtemp(prefix="school_test_media_")


def tearDownModule():
    #Cleanup test media directory after the test module finishes
    shutil.rmtree(TEST_MEDIA_ROOT, ignore_errors=True)


def _png_bytes() -> bytes:
    #Return a tiny valid PNG file (1x1)
    return (
        b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR\x00\x00\x00\x01\x00\x00\x00\x01"
        b"\x08\x06\x00\x00\x00\x1f\x15\xc4\x89\x00\x00\x00\x0cIDAT\x08\xd7c\xf8\xff\xff?\x00\x05\xfe\x02\xfe"
        b"\xa7\x8d\xa1\x8d\x00\x00\x00\x00IEND\xaeB`\x82"
    )


@override_settings(MEDIA_ROOT=TEST_MEDIA_ROOT)
class EventsViewsAndApiTests(TestCase):
    #Tests for Events page filtering + Events API upcoming endpoint

    def setUp(self):
        self.api_client = APIClient()

    def _create_event(
        self,
        *,
        title: str,
        start_dt: datetime,
        event_type: str = "other",
        with_image: bool = False,
    ) -> Event:
        data = {
            "title": title,
            "description": "desc",
            "event_type": event_type,
            "start_date": start_dt,
            "location": "school",
            "is_public": True,
        }
        if with_image:
            data["image"] = SimpleUploadedFile("test.png", _png_bytes(), content_type="image/png")
        return Event.objects.create(**data)

    def test_events_upcoming_includes_today_even_if_time_has_passed(self):
        #Event earlier today should still appear when time=upcoming (date-based)
        fixed_now = datetime(2025, 12, 23, 14, 0, 0, tzinfo=dt_timezone.utc)
        event_today_morning = datetime(2025, 12, 23, 7, 35, 0, tzinfo=dt_timezone.utc)
        event_yesterday = datetime(2025, 12, 22, 10, 0, 0, tzinfo=dt_timezone.utc)

        self._create_event(title="today event", start_dt=event_today_morning)
        self._create_event(title="yesterday event", start_dt=event_yesterday)

        url = reverse("school:events")
        with patch("django.utils.timezone.now", return_value=fixed_now):
            resp = self.client.get(url, {"time": "upcoming"})

        self.assertEqual(resp.status_code, 200)
        self.assertContains(resp, "today event")
        self.assertNotContains(resp, "yesterday event")

    def test_events_past_excludes_today(self):
        #When time=past, only events before today should show (date-based)
        fixed_now = datetime(2025, 12, 23, 14, 0, 0, tzinfo=dt_timezone.utc)
        event_today_morning = datetime(2025, 12, 23, 7, 35, 0, tzinfo=dt_timezone.utc)
        event_yesterday = datetime(2025, 12, 22, 10, 0, 0, tzinfo=dt_timezone.utc)

        self._create_event(title="today event", start_dt=event_today_morning)
        self._create_event(title="yesterday event", start_dt=event_yesterday)

        url = reverse("school:events")
        with patch("django.utils.timezone.now", return_value=fixed_now):
            resp = self.client.get(url, {"time": "past"})

        self.assertEqual(resp.status_code, 200)
        self.assertContains(resp, "yesterday event")
        self.assertNotContains(resp, "today event")

    def test_events_all_shows_both_today_and_yesterday(self):
        fixed_now = datetime(2025, 12, 23, 14, 0, 0, tzinfo=dt_timezone.utc)
        event_today_morning = datetime(2025, 12, 23, 7, 35, 0, tzinfo=dt_timezone.utc)
        event_yesterday = datetime(2025, 12, 22, 10, 0, 0, tzinfo=dt_timezone.utc)

        self._create_event(title="today event", start_dt=event_today_morning)
        self._create_event(title="yesterday event", start_dt=event_yesterday)

        url = reverse("school:events")
        with patch("django.utils.timezone.now", return_value=fixed_now):
            resp = self.client.get(url, {"time": "all"})

        self.assertEqual(resp.status_code, 200)
        self.assertContains(resp, "today event")
        self.assertContains(resp, "yesterday event")

    def test_events_filter_by_type(self):
        fixed_now = datetime(2025, 12, 23, 14, 0, 0, tzinfo=dt_timezone.utc)
        dt1 = datetime(2025, 12, 23, 10, 0, 0, tzinfo=dt_timezone.utc)

        self._create_event(title="sports event", start_dt=dt1, event_type="sports")
        self._create_event(title="other event", start_dt=dt1, event_type="other")

        url = reverse("school:events")
        with patch("django.utils.timezone.now", return_value=fixed_now):
            resp = self.client.get(url, {"time": "all", "type": "sports"})

        self.assertEqual(resp.status_code, 200)
        self.assertContains(resp, "sports event")
        self.assertNotContains(resp, "other event")

    def test_events_template_renders_image_if_present(self):
        #The Events page HTML should include event.image.url when an image exists
        fixed_now = datetime(2025, 12, 23, 14, 0, 0, tzinfo=dt_timezone.utc)
        dt1 = datetime(2025, 12, 23, 7, 35, 0, tzinfo=dt_timezone.utc)

        ev = self._create_event(title="with image", start_dt=dt1, with_image=True)

        url = reverse("school:events")
        with patch("django.utils.timezone.now", return_value=fixed_now):
            resp = self.client.get(url, {"time": "all"})

        self.assertEqual(resp.status_code, 200)
        self.assertTrue(ev.image)
        self.assertContains(resp, ev.image.url)

    def test_api_upcoming_includes_today(self):
        #/api/events/upcoming/ should include events happening today (date-based)
        fixed_now = datetime(2025, 12, 23, 14, 0, 0, tzinfo=dt_timezone.utc)
        event_today_morning = datetime(2025, 12, 23, 7, 35, 0, tzinfo=dt_timezone.utc)
        event_yesterday = datetime(2025, 12, 22, 10, 0, 0, tzinfo=dt_timezone.utc)

        self._create_event(title="today event", start_dt=event_today_morning)
        self._create_event(title="yesterday event", start_dt=event_yesterday)

        url = reverse("event-upcoming")
        with patch("django.utils.timezone.now", return_value=fixed_now):
            resp = self.api_client.get(url)

        self.assertEqual(resp.status_code, 200)
        titles = [item.get("title") for item in resp.json()]
        self.assertIn("today event", titles)
        self.assertNotIn("yesterday event", titles)


