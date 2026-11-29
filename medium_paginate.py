def paginate(items, page, page_size):
    """Return one page of items using one-based page numbering."""
    if page < 1 or page_size < 1:
        raise ValueError("page and page_size must be positive")
    start = page * page_size
    end = start + page_size
    return items[start:end]
