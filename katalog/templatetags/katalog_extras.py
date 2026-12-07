from django import template

from katalog.models import format_delka

register = template.Library()


@register.filter
def delka(sekundy):
    """{{ celkova_delka|delka }} -> '12:05'"""
    return format_delka(sekundy)


@register.filter
def pocet_pisni(pocet):
    """Správný český tvar: 1 píseň, 2–4 písně, 0 a 5+ písní."""
    pocet = int(pocet or 0)
    if pocet == 1:
        return "1 píseň"
    if 2 <= pocet <= 4:
        return f"{pocet} písně"
    return f"{pocet} písní"
