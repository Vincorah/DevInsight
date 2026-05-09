from django import template
from blog.models import Category

register = template.Library()


@register.simple_tag
def get_categories():
    """Return all categories for use in templates (e.g. footer)."""
    return Category.objects.all()
