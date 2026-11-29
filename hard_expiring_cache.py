def is_fresh(created_at, ttl, now):
    """Return whether a cache entry has not yet reached its expiration time."""
    return now - created_at <= ttl
