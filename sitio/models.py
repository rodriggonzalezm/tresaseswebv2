from django.db import models


LANGUAGE_CHOICES = (
    ("es", "Español"),
    ("en", "English"),
)


class SiteSettings(models.Model):
    nombre = models.CharField(max_length=120, default="Tres Ases")
    logo = models.ImageField(upload_to="marca/", blank=True)
    logo_estatico = models.CharField(max_length=180, blank=True, help_text="Ruta static alternativa")
    email = models.EmailField(blank=True)
    telefono = models.CharField(max_length=80, blank=True)
    whatsapp = models.CharField(max_length=80, blank=True)
    direccion_es = models.CharField(max_length=180, blank=True)
    direccion_en = models.CharField(max_length=180, blank=True)
    instagram = models.URLField(blank=True)
    facebook = models.URLField(blank=True)
    linkedin = models.URLField(blank=True)
    texto_footer_es = models.CharField(max_length=220, blank=True)
    texto_footer_en = models.CharField(max_length=220, blank=True)

    class Meta:
        verbose_name = "Configuración del sitio"
        verbose_name_plural = "Configuración del sitio"

    def __str__(self):
        return self.nombre


class HomeHero(models.Model):
    idioma = models.CharField(max_length=2, choices=LANGUAGE_CHOICES, unique=True)
    etiqueta = models.CharField(max_length=80)
    titulo = models.CharField(max_length=130)
    bajada = models.TextField()
    cta_principal = models.CharField(max_length=60)
    cta_secundario = models.CharField(max_length=60)
    imagen = models.ImageField(upload_to="hero/", blank=True)
    imagen_estatica = models.CharField(max_length=180, blank=True)
    activo = models.BooleanField(default=True)

    class Meta:
        verbose_name = "Portada"
        verbose_name_plural = "Portadas"

    def __str__(self):
        return "Portada {}".format(self.get_idioma_display())


class Stat(models.Model):
    idioma = models.CharField(max_length=2, choices=LANGUAGE_CHOICES)
    valor = models.CharField(max_length=30)
    etiqueta = models.CharField(max_length=90)
    orden = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["orden", "id"]
        verbose_name = "Indicador"
        verbose_name_plural = "Indicadores"

    def __str__(self):
        return "{} {}".format(self.valor, self.etiqueta)


class ContentSection(models.Model):
    KIND_CHOICES = (
        ("identity", "Identidad"),
        ("production", "Producción"),
        ("exports", "Exportación"),
        ("domestic", "Mercado interno"),
        ("quality", "Calidad"),
        ("health", "Vida saludable"),
    )
    idioma = models.CharField(max_length=2, choices=LANGUAGE_CHOICES)
    tipo = models.CharField(max_length=20, choices=KIND_CHOICES)
    ceja = models.CharField(max_length=80, blank=True)
    titulo = models.CharField(max_length=130)
    cuerpo = models.TextField()
    imagen = models.ImageField(upload_to="secciones/", blank=True)
    imagen_estatica = models.CharField(max_length=180, blank=True)
    orden = models.PositiveIntegerField(default=0)
    destacado = models.BooleanField(default=False)

    class Meta:
        ordering = ["orden", "id"]
        unique_together = ("idioma", "tipo")
        verbose_name = "Sección"
        verbose_name_plural = "Secciones"

    def __str__(self):
        return "{} ({})".format(self.get_tipo_display(), self.get_idioma_display())


class Product(models.Model):
    idioma = models.CharField(max_length=2, choices=LANGUAGE_CHOICES)
    nombre = models.CharField(max_length=80)
    descripcion = models.TextField()
    temporada = models.CharField(max_length=120, blank=True)
    imagen = models.ImageField(upload_to="productos/", blank=True)
    imagen_estatica = models.CharField(max_length=180, blank=True)
    orden = models.PositiveIntegerField(default=0)
    activo = models.BooleanField(default=True)

    class Meta:
        ordering = ["orden", "id"]
        verbose_name = "Producto"
        verbose_name_plural = "Productos"

    def __str__(self):
        return "{} ({})".format(self.nombre, self.get_idioma_display())


class ProcessStep(models.Model):
    idioma = models.CharField(max_length=2, choices=LANGUAGE_CHOICES)
    numero = models.CharField(max_length=8)
    titulo = models.CharField(max_length=90)
    descripcion = models.TextField()
    orden = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["orden", "id"]
        verbose_name = "Paso operativo"
        verbose_name_plural = "Pasos operativos"

    def __str__(self):
        return "{} {}".format(self.numero, self.titulo)


class NewsItem(models.Model):
    idioma = models.CharField(max_length=2, choices=LANGUAGE_CHOICES)
    titulo = models.CharField(max_length=140)
    resumen = models.TextField()
    fecha = models.DateField()
    link = models.URLField(blank=True)
    imagen = models.ImageField(upload_to="noticias/", blank=True)
    imagen_estatica = models.CharField(max_length=180, blank=True)
    publicado = models.BooleanField(default=True)

    class Meta:
        ordering = ["-fecha", "-id"]
        verbose_name = "Novedad"
        verbose_name_plural = "Novedades"

    def __str__(self):
        return self.titulo


class SitePage(models.Model):
    idioma = models.CharField(max_length=2, choices=LANGUAGE_CHOICES)
    slug = models.SlugField(max_length=80)
    menu_label = models.CharField(max_length=80)
    ceja = models.CharField(max_length=90, blank=True)
    titulo = models.CharField(max_length=150)
    bajada = models.TextField()
    cuerpo = models.TextField(blank=True)
    imagen = models.ImageField(upload_to="paginas/", blank=True)
    imagen_estatica = models.CharField(max_length=180, blank=True)
    orden = models.PositiveIntegerField(default=0)
    activo = models.BooleanField(default=True)

    class Meta:
        ordering = ["orden", "id"]
        unique_together = ("idioma", "slug")
        verbose_name = "Página"
        verbose_name_plural = "Páginas"

    def __str__(self):
        return "{} ({})".format(self.titulo, self.get_idioma_display())


class PageItem(models.Model):
    page = models.ForeignKey(SitePage, on_delete=models.CASCADE, related_name="items")
    titulo = models.CharField(max_length=120)
    subtitulo = models.CharField(max_length=140, blank=True)
    detalle = models.TextField(blank=True)
    dato = models.CharField(max_length=120, blank=True)
    imagen = models.ImageField(upload_to="paginas/items/", blank=True)
    imagen_estatica = models.CharField(max_length=180, blank=True)
    orden = models.PositiveIntegerField(default=0)
    destacado = models.BooleanField(default=False)

    class Meta:
        ordering = ["orden", "id"]
        verbose_name = "Ítem de página"
        verbose_name_plural = "Ítems de página"

    def __str__(self):
        return self.titulo


class ContactMessage(models.Model):
    nombre = models.CharField(max_length=120)
    empresa = models.CharField(max_length=140, blank=True)
    email = models.EmailField()
    pais = models.CharField(max_length=90, blank=True)
    mensaje = models.TextField()
    creado = models.DateTimeField(auto_now_add=True)
    leido = models.BooleanField(default=False)

    class Meta:
        ordering = ["-creado"]
        verbose_name = "Mensaje de contacto"
        verbose_name_plural = "Mensajes de contacto"

    def __str__(self):
        return "{} - {}".format(self.nombre, self.email)


class JobApplication(models.Model):
    nombre = models.CharField(max_length=120)
    email = models.EmailField()
    telefono = models.CharField(max_length=80, blank=True)
    area = models.CharField(max_length=120, blank=True)
    mensaje = models.TextField(blank=True)
    cv = models.FileField(upload_to="cv/")
    creado = models.DateTimeField(auto_now_add=True)
    revisado = models.BooleanField(default=False)

    class Meta:
        ordering = ["-creado"]
        verbose_name = "CV recibido"
        verbose_name_plural = "CV recibidos"

    def __str__(self):
        return "{} - {}".format(self.nombre, self.email)


class NewsletterSubscriber(models.Model):
    email = models.EmailField(unique=True)
    idioma = models.CharField(max_length=2, choices=LANGUAGE_CHOICES, default="es")
    creado = models.DateTimeField(auto_now_add=True)
    activo = models.BooleanField(default=True)

    class Meta:
        ordering = ["-creado"]
        verbose_name = "Suscriptor"
        verbose_name_plural = "Suscriptores"

    def __str__(self):
        return self.email
