from django import template

register = template.Library()


@register.filter
def get_attr(obj, attr):
    """Get an attribute from an object dynamically."""
    if obj is None:
        return None
    
    # Handle callable attributes (methods)
    if hasattr(obj, attr):
        value = getattr(obj, attr)
        if callable(value):
            try:
                return value()
            except:
                return value
        return value
    
    # Handle dictionary-style access
    if hasattr(obj, '__getitem__'):
        try:
            return obj[attr]
        except (KeyError, TypeError):
            pass
    
    return None


@register.filter
def get_item(dictionary, key):
    """Get an item from a dictionary."""
    if dictionary is None:
        return None
    return dictionary.get(key)
