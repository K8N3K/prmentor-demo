import math


def seconds_until_next_utc_midnight(timestamp):
    """Return seconds until the strictly next UTC midnight."""
    return 86400 - (timestamp % 86400)
