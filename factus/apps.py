from django.apps import AppConfig


class FactusConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'factus'

    def ready(self):
        from django.contrib.auth import get_user_model
        from django.db.models.signals import post_migrate

        def create_default_admin(sender, **kwargs):
            User = get_user_model()
            if not User.objects.filter(username='admin').exists():
                User.objects.create_superuser(username='admin', password='admin', email='admin@example.com')

        post_migrate.connect(create_default_admin, sender=self)
