def retry_delay(attempt, base_delay=1.0, max_delay=60.0):
    """Return capped exponential backoff for a one-based attempt number."""
    if attempt < 1:
        raise ValueError("attempt must be at least 1")
    return min(max_delay, base_delay * (2 ** attempt))
