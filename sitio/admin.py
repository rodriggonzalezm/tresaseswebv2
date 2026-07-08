from django.contrib import admin

from .models import (
    ContactMessage,
    ContentSection,
    HomeHero,
    JobApplication,
    NewsItem,
    NewsletterSubscriber,
    PageItem,
    ProcessStep,
    Product,
    SitePage,
    SiteSettings,
    Stat,
)


class PageItemInline(admin.StackedInline):
    model = PageItem
    extra = 0
    fields = ("titulo", "subtitulo", "detalle", "dato", "imagen", "imagen_estatica", "orden", "destacado")


@admin.register(SiteSettings)
class SiteSettingsAdmin(admin.ModelAdmin):
    fieldsets = (
        ("Marca", {"fields": ("nombre", "logo", "logo_estatico")}),
        ("Contacto", {"fields": ("email", "telefono", "whatsapp", "direccion_es", "direccion_en")}),
        ("Redes", {"fields": ("instagram", "facebook", "linkedin")}),
        ("Footer bilingüe", {"fields": ("texto_footer_es", "texto_footer_en")}),
    )

    def has_add_permission(self, request):
        if SiteSettings.objects.exists():
            return False
        return super().has_add_permission(request)


@admin.register(HomeHero)
class HomeHeroAdmin(admin.ModelAdmin):
    list_display = ("idioma", "titulo", "activo")
    list_filter = ("idioma", "activo")


@admin.register(Stat)
class StatAdmin(admin.ModelAdmin):
    list_display = ("valor", "etiqueta", "idioma", "orden")
    list_editable = ("orden",)
    list_filter = ("idioma",)


@admin.register(ContentSection)
class ContentSectionAdmin(admin.ModelAdmin):
    list_display = ("titulo", "tipo", "idioma", "orden", "destacado")
    list_editable = ("orden", "destacado")
    list_filter = ("idioma", "tipo", "destacado")
    search_fields = ("titulo", "cuerpo")


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ("nombre", "idioma", "temporada", "orden", "activo")
    list_editable = ("orden", "activo")
    list_filter = ("idioma", "activo")
    search_fields = ("nombre", "descripcion")


@admin.register(ProcessStep)
class ProcessStepAdmin(admin.ModelAdmin):
    list_display = ("numero", "titulo", "idioma", "orden")
    list_editable = ("orden",)
    list_filter = ("idioma",)


@admin.register(NewsItem)
class NewsItemAdmin(admin.ModelAdmin):
    list_display = ("titulo", "idioma", "fecha", "publicado")
    list_editable = ("publicado",)
    list_filter = ("idioma", "publicado", "fecha")
    search_fields = ("titulo", "resumen")


@admin.register(SitePage)
class SitePageAdmin(admin.ModelAdmin):
    list_display = ("menu_label", "titulo", "slug", "idioma", "orden", "activo")
    list_editable = ("orden", "activo")
    list_filter = ("idioma", "activo")
    search_fields = ("titulo", "bajada", "cuerpo", "slug")
    prepopulated_fields = {"slug": ("menu_label",)}
    inlines = [PageItemInline]


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ("nombre", "empresa", "email", "pais", "creado", "leido")
    list_editable = ("leido",)
    list_filter = ("leido", "pais", "creado")
    search_fields = ("nombre", "empresa", "email", "mensaje")
    readonly_fields = ("creado",)


@admin.register(JobApplication)
class JobApplicationAdmin(admin.ModelAdmin):
    list_display = ("nombre", "email", "telefono", "area", "creado", "revisado")
    list_editable = ("revisado",)
    list_filter = ("revisado", "area", "creado")
    search_fields = ("nombre", "email", "telefono", "area", "mensaje")
    readonly_fields = ("creado",)


@admin.register(NewsletterSubscriber)
class NewsletterSubscriberAdmin(admin.ModelAdmin):
    list_display = ("email", "idioma", "creado", "activo")
    list_editable = ("activo",)
    list_filter = ("idioma", "activo", "creado")
    search_fields = ("email",)
