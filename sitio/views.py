from django.conf import settings as django_settings
from django.core.mail import EmailMessage, send_mail
from django.shortcuts import redirect, render
from django.views.decorators.http import require_POST

from .models import (
    ContactMessage,
    ContentSection,
    HomeHero,
    JobApplication,
    NewsItem,
    NewsletterSubscriber,
    ProcessStep,
    Product,
    SitePage,
    SiteSettings,
    Stat,
)


COPY = {
    "es": {
        "nav_identity": "Identidad",
        "nav_products": "Productos",
        "nav_exports": "Exportación",
        "nav_market": "Mercado argentino",
        "nav_contact": "Contacto",
        "language": "English",
        "alt_lang": "en",
        "stats_title": "Una operación integrada desde la chacra hasta el mundo.",
        "products_title": "Frutas con origen, temporada y destino claro.",
        "process_title": "Control de punta a punta",
        "news_title": "Novedades y cultura de fruta fresca",
        "contact_title": "Hablemos de la próxima temporada",
        "contact_body": "Compradores, distribuidores y aliados comerciales pueden contactarnos para coordinar disponibilidad, calibres, destinos y logística.",
        "form_name": "Nombre",
        "form_company": "Empresa",
        "form_country": "País",
        "form_email": "Email",
        "form_message": "Mensaje",
        "form_submit": "Enviar consulta",
        "form_phone": "Telefono",
        "cv_title": "Trabajá con nosotros",
        "cv_body": "Si querés formar parte de nuestros equipos de producción, empaque, logística o administración, dejanos tus datos y adjuntá tu CV.",
        "cv_area": "Área de interés",
        "cv_file": "Curriculum vitae",
        "cv_submit": "Enviar CV",
        "newsletter_title": "Recibir novedades",
        "newsletter_submit": "Suscribirme",
        "sent": "Gracias. Recibimos tu consulta y quedará disponible en el panel de administración.",
        "cv_sent": "Gracias. Tu CV fue recibido correctamente.",
        "newsletter_sent": "Listo. Tu email quedó suscripto.",
        "season": "Temporada",
        "read_more": "Leer más",
        "admin": "Administrar sitio",
        "seal_origin": "Alto Valle, Argentina",
        "seal_quality": "Producción integrada",
        "seal_export": "Perfil exportador",
        "manifesto": "Una marca fruticola no se recuerda por decir que tiene calidad. Se recuerda cuando cada imagen, cada dato y cada contacto transmiten confianza antes de la primera llamada.",
        "destinations_title": "Preparados para compradores que exigen precisión.",
        "destinations_body": "Coordinamos disponibilidad, calibres, presentaciones y documentacion con una comunicacion clara para cada destino comercial.",
        "trade_1": "Trazabilidad",
        "trade_2": "Programa comercial",
        "trade_3": "Logística",
        "trade_4": "Marca argentina",
        "commercial_title": "Una plataforma comercial para decidir con confianza.",
        "commercial_body": "Marcas, catálogo, calendario y exportación quedan ordenados para compradores, distribuidores y equipos internos.",
        "commercial_cta": "Ver sección",
    },
    "en": {
        "nav_identity": "Identity",
        "nav_products": "Products",
        "nav_exports": "Exports",
        "nav_market": "Argentine market",
        "nav_contact": "Contact",
        "language": "Español",
        "alt_lang": "es",
        "stats_title": "An integrated operation from the orchard to global markets.",
        "products_title": "Fruit with a clear origin, season and destination.",
        "process_title": "End-to-end control",
        "news_title": "News and fresh-fruit culture",
        "contact_title": "Let us talk about the next season",
        "contact_body": "Buyers, distributors and commercial partners can contact us to coordinate availability, sizes, destinations and logistics.",
        "form_name": "Name",
        "form_company": "Company",
        "form_country": "Country",
        "form_email": "Email",
        "form_message": "Message",
        "form_submit": "Send inquiry",
        "form_phone": "Phone",
        "cv_title": "Work with us",
        "cv_body": "If you would like to join our production, packing, logistics or administration teams, leave your details and attach your resume.",
        "cv_area": "Area of interest",
        "cv_file": "Resume",
        "cv_submit": "Send resume",
        "newsletter_title": "Receive updates",
        "newsletter_submit": "Subscribe",
        "sent": "Thank you. Your inquiry was received and is available in the administration panel.",
        "cv_sent": "Thank you. Your resume was received successfully.",
        "newsletter_sent": "Done. Your email has been subscribed.",
        "season": "Season",
        "read_more": "Read more",
        "admin": "Site admin",
        "seal_origin": "Upper Valley, Argentina",
        "seal_quality": "Integrated production",
        "seal_export": "Export profile",
        "manifesto": "A fruit brand is not remembered because it says it has quality. It is remembered when every image, every fact and every contact point builds trust before the first call.",
        "destinations_title": "Prepared for buyers who demand precision.",
        "destinations_body": "We coordinate availability, sizes, presentations and documentation with clear communication for every commercial destination.",
        "trade_1": "Traceability",
        "trade_2": "Commercial program",
        "trade_3": "Logistics",
        "trade_4": "Argentine brand",
        "commercial_title": "A commercial platform for confident decisions.",
        "commercial_body": "Brands, catalog, calendar and exports are organized for buyers, distributors and internal teams.",
        "commercial_cta": "View section",
    },
}


def normalize_lang(lang):
    return lang if lang in COPY else "es"


def home(request, lang="es"):
    lang = normalize_lang(lang)
    if request.path == "/":
        return redirect("home_lang", lang=lang)

    sections = {section.tipo: section for section in ContentSection.objects.filter(idioma=lang)}
    nav_pages_qs = SitePage.objects.filter(idioma=lang, activo=True)
    context = {
        "lang": lang,
        "copy": COPY[lang],
        "settings": SiteSettings.objects.first(),
        "nav_pages": nav_pages_qs[:12],
        "commercial_pages": nav_pages_qs.filter(slug__in=["marcas", "catalogo", "calendario-fruticola", "exportacion"]),
        "hero": HomeHero.objects.filter(idioma=lang, activo=True).first(),
        "stats": Stat.objects.filter(idioma=lang)[:4],
        "sections": sections,
        "products": Product.objects.filter(idioma=lang, activo=True)[:6],
        "steps": ProcessStep.objects.filter(idioma=lang)[:6],
        "news": NewsItem.objects.filter(idioma=lang, publicado=True)[:3],
        "sent": request.GET.get("sent") == "1",
        "cv_sent": request.GET.get("cv") == "1",
        "newsletter_sent": request.GET.get("newsletter") == "1",
    }
    return render(request, "sitio/home.html", context)


def site_page(request, lang, slug):
    lang = normalize_lang(lang)
    page = SitePage.objects.filter(idioma=lang, slug=slug, activo=True).prefetch_related("items").first()
    if not page:
        return redirect("home_lang", lang=lang)
    context = {
        "lang": lang,
        "copy": COPY[lang],
        "settings": SiteSettings.objects.first(),
        "nav_pages": SitePage.objects.filter(idioma=lang, activo=True)[:9],
        "page": page,
        "items": page.items.all(),
        "sent": request.GET.get("sent") == "1",
        "cv_sent": request.GET.get("cv") == "1",
        "newsletter_sent": request.GET.get("newsletter") == "1",
    }
    return render(request, "sitio/page.html", context)


@require_POST
def contact(request):
    lang = normalize_lang(request.POST.get("lang", "es"))
    next_url = request.POST.get("next") or "/{}/?sent=1#contacto".format(lang)
    message = ContactMessage.objects.create(
        nombre=request.POST.get("nombre", "").strip(),
        empresa=request.POST.get("empresa", "").strip(),
        pais=request.POST.get("pais", "").strip(),
        email=request.POST.get("email", "").strip(),
        mensaje=request.POST.get("mensaje", "").strip(),
    )
    send_mail(
        "Nueva consulta web - Tres Ases",
        "Nombre: {}\nEmpresa: {}\nPaís: {}\nEmail: {}\n\n{}".format(
            message.nombre, message.empresa, message.pais, message.email, message.mensaje
        ),
        django_settings.DEFAULT_FROM_EMAIL,
        [django_settings.SITE_NOTIFICATION_EMAIL],
        fail_silently=True,
    )
    return redirect(next_url)


@require_POST
def apply_job(request):
    lang = normalize_lang(request.POST.get("lang", "es"))
    next_url = request.POST.get("next") or "/{}/?cv=1#cv".format(lang)
    application = JobApplication.objects.create(
        nombre=request.POST.get("nombre", "").strip(),
        email=request.POST.get("email", "").strip(),
        telefono=request.POST.get("telefono", "").strip(),
        area=request.POST.get("area", "").strip(),
        mensaje=request.POST.get("mensaje", "").strip(),
        cv=request.FILES["cv"],
    )
    email = EmailMessage(
        "Nuevo CV recibido - Tres Ases",
        "Nombre: {}\nEmail: {}\nTeléfono: {}\nÁrea: {}\n\n{}".format(
            application.nombre, application.email, application.telefono, application.area, application.mensaje
        ),
        django_settings.DEFAULT_FROM_EMAIL,
        [django_settings.SITE_NOTIFICATION_EMAIL],
    )
    email.attach_file(application.cv.path)
    email.send(fail_silently=True)
    return redirect(next_url)


@require_POST
def newsletter(request):
    lang = normalize_lang(request.POST.get("lang", "es"))
    next_url = request.POST.get("next") or "/{}/?newsletter=1#newsletter".format(lang)
    email = request.POST.get("email", "").strip()
    if email:
        NewsletterSubscriber.objects.update_or_create(email=email, defaults={"idioma": lang, "activo": True})
    return redirect(next_url)
