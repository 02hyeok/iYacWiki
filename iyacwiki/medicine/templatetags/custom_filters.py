from django import template

register = template.Library()


@register.filter(name='parse_long_data')
def parse_long_data(value):
    if len(value) > 50:
        split_value = value.split('(')
        if len(split_value) > 1:
            return split_value[0].strip()
    return value

