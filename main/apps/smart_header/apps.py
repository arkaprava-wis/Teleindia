from django.apps import AppConfig


class SmartHeaderConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'apps.smart_header'

    def ready(self):
        import apps.smart_header.signals
