from django.core.management import call_command
from django.core.management.base import BaseCommand

from sitio.models import HomeHero, SitePage, SiteSettings


class Command(BaseCommand):
    help = "Carga contenido inicial solo si el sitio esta vacio."

    def handle(self, *args, **options):
        if SiteSettings.objects.exists() and HomeHero.objects.exists() and SitePage.objects.exists():
            self.stdout.write(self.style.SUCCESS("Contenido inicial ya existe. No se pisa el admin."))
            return

        call_command("seed_site")
