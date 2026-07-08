from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import TestCase
from django.urls import reverse

from .management.commands.seed_site import Command as SeedCommand
from .models import ContactMessage, JobApplication, NewsletterSubscriber, SitePage


class PublicSiteTests(TestCase):
    def setUp(self):
        SeedCommand().handle()

    def test_home_renders_in_spanish_and_english(self):
        spanish = self.client.get("/es/")
        english = self.client.get("/en/")

        self.assertContains(spanish, "Origen, calidad y escala")
        self.assertContains(english, "Origin, quality and scale")

    def test_internal_pages_render(self):
        self.assertEqual(SitePage.objects.count(), 24)

        for url in [
            "/es/identidad/",
            "/es/nuestra-cosecha/",
            "/es/otras-frutas/",
            "/es/marcas/",
            "/es/exportacion/",
            "/es/calendario-fruticola/",
            "/es/mercado-argentino/",
            "/es/catalogo/",
            "/es/recetas/",
            "/es/vida-saludable/",
            "/es/contacto/",
            "/es/trabaja-con-nosotros/",
            "/en/identidad/",
            "/en/marcas/",
            "/en/catalogo/",
            "/en/exportacion/",
            "/en/contacto/",
        ]:
            response = self.client.get(url)
            self.assertEqual(response.status_code, 200, url)

    def test_contact_form_stores_message(self):
        response = self.client.post(
            reverse("contact"),
            {
                "lang": "es",
                "nombre": "Comprador",
                "empresa": "Importadora",
                "pais": "Brasil",
                "email": "buyer@example.com",
                "mensaje": "Necesito disponibilidad de peras.",
            },
        )

        self.assertEqual(response.status_code, 302)
        self.assertEqual(ContactMessage.objects.count(), 1)

    def test_newsletter_stores_subscriber(self):
        response = self.client.post(reverse("newsletter"), {"lang": "en", "email": "sales@example.com"})

        self.assertEqual(response.status_code, 302)
        self.assertEqual(NewsletterSubscriber.objects.get().idioma, "en")

    def test_cv_form_stores_application(self):
        cv = SimpleUploadedFile("cv.pdf", b"%PDF-1.4 test", content_type="application/pdf")
        response = self.client.post(
            reverse("apply_job"),
            {
                "lang": "es",
                "nombre": "Postulante",
                "email": "talento@example.com",
                "telefono": "123",
                "area": "Empaque",
                "mensaje": "Me interesa sumarme.",
                "cv": cv,
            },
        )

        self.assertEqual(response.status_code, 302)
        self.assertEqual(JobApplication.objects.count(), 1)
