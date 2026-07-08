# Tres Ases Django

Sitio institucional bilingüe para Tres Ases, administrable desde Django.

## Qué incluye

- Home pública en español: `http://127.0.0.1:8018/es/`
- Home pública en inglés: `http://127.0.0.1:8018/en/`
- Panel admin: `http://127.0.0.1:8018/admin/`
- Contenido editable por idioma: portada, indicadores, secciones, productos, proceso y novedades.
- Imágenes editables desde admin, con imágenes iniciales locales tomadas del sitio actual.
- Formulario comercial guardado en admin y enviado por email.
- Formulario de CV con archivo adjunto guardado en admin y enviado por email.
- Newsletter guardada en admin.

## Usuario de prueba

- Usuario: `admin`
- Clave: `admin123`

Cambiar esta clave antes de publicar.

## Ejecutar local

```bash
python manage.py migrate
python manage.py seed_site
python manage.py runserver 127.0.0.1:8018
```

## Configurar correo real

Por defecto el proyecto usa consola para probar emails sin enviar nada externo. Para enviar correos reales, configurar estas variables de entorno antes de iniciar Django:

```bash
EMAIL_BACKEND=django.core.mail.backends.smtp.EmailBackend
EMAIL_HOST=smtp.tu-proveedor.com
EMAIL_PORT=587
EMAIL_HOST_USER=usuario@tresases.com.ar
EMAIL_HOST_PASSWORD=clave-segura
EMAIL_USE_TLS=1
DEFAULT_FROM_EMAIL=web@tresases.com.ar
SITE_NOTIFICATION_EMAIL=ventas@tresases.com.ar
```

`SITE_NOTIFICATION_EMAIL` es el correo que recibirá consultas comerciales y CVs.

## Archivos importantes

- `sitio/models.py`: modelos administrables.
- `sitio/admin.py`: organización del panel admin.
- `sitio/views.py`: home, contacto, CV y newsletter.
- `sitio/templates/sitio/home.html`: plantilla principal.
- `sitio/static/sitio/css/site.css`: diseño visual responsive.
- `sitio/management/commands/seed_site.py`: carga inicial bilingüe.
