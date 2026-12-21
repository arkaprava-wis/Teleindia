from datetime import datetime
from io import BytesIO
from tempfile import TemporaryDirectory

from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import RequestFactory, TestCase, override_settings
from django.utils.datastructures import MultiValueDict
from django.urls import reverse
from django.utils import timezone
from PIL import Image

from apps.backend.views import EventCreateView, EventUpdateView

from .forms import EventForm
from .models import Event, EventGallery


def make_test_image(name):
    image = Image.new('RGB', (1, 1), color='white')
    image_file = BytesIO()
    image.save(image_file, format='PNG')
    return SimpleUploadedFile(name, image_file.getvalue(), content_type='image/png')


class EventCalendarViewTests(TestCase):
    def setUp(self):
        Event.objects.create(
            title='Internal planning',
            date=timezone.make_aware(datetime(2026, 12, 4)),
            location='Main office',
            event_type=Event.EventType.INTERNAL,
        )
        Event.objects.create(
            title='Public conference',
            date=timezone.make_aware(datetime(2026, 12, 5)),
            location='Convention center',
            event_type=Event.EventType.EXTERNAL,
        )
        Event.objects.create(
            title='Inactive event',
            date=timezone.make_aware(datetime(2026, 12, 6)),
            location='Main office',
            is_active=False,
        )

    def test_calendar_includes_active_events_with_date_and_type(self):
        response = self.client.get(reverse('events_calendar'))

        self.assertEqual(response.status_code, 200)
        self.assertTrue(
            any(
                item.title == 'Events' and item.url == '/events/'
                for item in response.context['top_headers']
            )
        )
        self.assertEqual(
            response.context['calendar_events'],
            [
                {
                    'id': Event.objects.get(title='Public conference').pk,
                    'title': 'Public conference',
                    'start': '2026-12-05',
                    'event_type': Event.EventType.EXTERNAL,
                    'description': '',
                    'location': 'Convention center',
                    'image': '',
                    'detail_url': '/event/public-conference/',
                },
                {
                    'id': Event.objects.get(title='Internal planning').pk,
                    'title': 'Internal planning',
                    'start': '2026-12-04',
                    'event_type': Event.EventType.INTERNAL,
                    'description': '',
                    'location': 'Main office',
                    'image': '',
                    'detail_url': '/event/internal-planning/',
                },
            ],
        )

    def test_event_form_does_not_require_location(self):
        form = EventForm(data={
            'title': 'Remote event',
            'description': '',
            'date': '2026-12-07',
            'location': '',
            'event_type': Event.EventType.INTERNAL,
        })

        self.assertTrue(form.is_valid(), form.errors)

    def test_event_form_accepts_multiple_photos_and_banner_selection(self):
        form = EventForm(
            data={
                'title': 'Photo event',
                'description': '',
                'date': '2026-12-07',
                'location': '',
                'event_type': Event.EventType.INTERNAL,
                'banner_image': 'upload:1',
            },
            files=MultiValueDict({
                'images': [
                    make_test_image('first.png'),
                    make_test_image('second.png'),
                ],
            }),
        )

        self.assertTrue(form.is_valid(), form.errors)
        self.assertEqual(len(form.cleaned_data['images']), 2)
        self.assertEqual(form.cleaned_data['banner_image'], 'upload:1')


class EventImageManagementTests(TestCase):
    def setUp(self):
        self.request_factory = RequestFactory()

    def event_form(self, *, files=None, banner_image='', delete_image=None):
        data = {
            'title': 'Photo event',
            'description': '',
            'date': '2026-12-07',
            'location': '',
            'event_type': Event.EventType.INTERNAL,
            'banner_image': banner_image,
        }
        if delete_image:
            data['delete-image'] = str(delete_image)
        return data, files or MultiValueDict()

    def test_selected_banner_remains_in_gallery_and_deletion_selects_replacement(self):
        with TemporaryDirectory() as media_root, override_settings(MEDIA_ROOT=media_root):
            data, files = self.event_form(
                banner_image='upload:1',
                files=MultiValueDict({
                    'images': [
                        make_test_image('first.png'),
                        make_test_image('banner.png'),
                    ],
                }),
            )
            form = EventForm(data=data, files=files)
            self.assertTrue(form.is_valid(), form.errors)

            create_view = EventCreateView()
            create_view.setup(self.request_factory.post('/backend/event/create/'))
            create_view.object = None
            create_view.form_valid(form)

            event = create_view.object
            self.assertEqual(event.images.count(), 2)
            self.assertEqual(
                event.featured_image.name,
                event.images.order_by('pk')[1].image.name,
            )
            context = create_view.get_context_data(form=form)
            self.assertEqual(len(context['event_images']), 2)
            self.assertEqual(
                sum(image['is_banner'] for image in context['event_images']),
                1,
            )

            banner_gallery_image = event.images.get(image=event.featured_image.name)
            data, files = self.event_form(
                delete_image=banner_gallery_image.pk,
            )
            form = EventForm(data=data, files=files, instance=event)
            self.assertTrue(form.is_valid(), form.errors)

            update_view = EventUpdateView()
            update_view.setup(
                self.request_factory.post('/backend/event/1/update/', data=data),
                pk=event.pk,
            )
            update_view.object = event
            update_view.form_valid(form)

            self.assertEqual(event.images.count(), 1)
            self.assertEqual(event.featured_image.name, event.images.first().image.name)


class EventDetailGalleryTests(TestCase):
    def test_featured_photo_is_main_image_and_not_repeated_in_thumbnails(self):
        event = Event.objects.create(
            title='Gallery event',
            date=timezone.make_aware(datetime(2026, 12, 7)),
            featured_image='event-gallery/banner.png',
        )
        banner_image = EventGallery.objects.create(
            event=event,
            image=event.featured_image.name,
        )
        other_image = EventGallery.objects.create(
            event=event,
            image='event-gallery/gallery.png',
        )

        response = self.client.get(event.detail_url)

        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            response.context['event_main_image'].name,
            event.featured_image.name,
        )
        self.assertEqual(
            [image['image'].name for image in response.context['event_gallery_thumbnails']],
            [banner_image.image.name, other_image.image.name],
        )
        self.assertEqual(
            [image['is_main'] for image in response.context['event_gallery_thumbnails']],
            [True, False],
        )
