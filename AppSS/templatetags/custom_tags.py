from django import template

register = template.Library()

@register.filter(name="get_field")
def get_field(obj, field_name):
    """Accede dinámicamente al valor de un campo"""
    return getattr(obj, field_name, "")
