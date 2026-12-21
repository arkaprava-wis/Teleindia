from django.db import migrations
from django.db.models import Max


def add_events_top_header(apps, schema_editor):
    TopHeader = apps.get_model('smart_header', 'TopHeader')
    db_alias = schema_editor.connection.alias
    top_headers = TopHeader.objects.using(db_alias)

    if not top_headers.filter(title='Events').exists():
        last_order = top_headers.aggregate(max_order=Max('order'))['max_order']
        top_headers.create(
            title='Events',
            url='/events/',
            order=(last_order if last_order is not None else -1) + 1,
        )


def remove_events_top_header(apps, schema_editor):
    TopHeader = apps.get_model('smart_header', 'TopHeader')
    TopHeader.objects.using(schema_editor.connection.alias).filter(
        title='Events',
        url='/events/',
    ).delete()


class Migration(migrations.Migration):

    dependencies = [
        ('smart_header', '0075_event_event_type_event_featured_image'),
    ]

    operations = [
        migrations.RunPython(add_events_top_header, remove_events_top_header),
    ]
