from django import template
from django.templatetags.static import static


register = template.Library()


@register.simple_tag
def image_url(obj):
    if not obj:
        return ""
    image = getattr(obj, "imagen", None) or getattr(obj, "logo", None)
    if image:
        try:
            return image.url
        except ValueError:
            pass
    static_path = getattr(obj, "imagen_estatica", "") or getattr(obj, "logo_estatico", "")
    if static_path:
        return static(static_path)
    return ""
