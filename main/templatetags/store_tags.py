from django import template

register = template.Library()

@register.filter
def stars(value):
    full = int(value)
    return '★' * full + '☆' * (5 - full)


@register.simple_tag
def sale_percent(price, old_price):
    if not old_price:
        return ''
    percent = round(100 - price * 100 / old_price)
    return f'−{percent}%'
