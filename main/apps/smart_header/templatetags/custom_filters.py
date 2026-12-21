from django import template

register = template.Library()

@register.filter
def splitlines(value):
    """Splits a string into a list of lines"""
    return value.splitlines()
