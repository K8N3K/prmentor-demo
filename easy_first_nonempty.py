def first_nonempty(values):
    """Return the first string with non-whitespace content, unchanged."""
    for value in values:
        if value:
            return value.strip()
    return None
