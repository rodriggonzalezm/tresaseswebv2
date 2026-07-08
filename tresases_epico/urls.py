from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import path

from sitio import views


urlpatterns = [
    path("admin/", admin.site.urls),
    path("contacto/", views.contact, name="contact"),
    path("trabaja-con-nosotros/", views.apply_job, name="apply_job"),
    path("newsletter/", views.newsletter, name="newsletter"),
    path("", views.home, name="home"),
    path("<str:lang>/", views.home, name="home_lang"),
    path("<str:lang>/<slug:slug>/", views.site_page, name="site_page"),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
