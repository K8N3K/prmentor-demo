def maximum_overlap(intervals):
    """Return peak overlap among valid half-open intervals."""
    events = []
    for start, end in intervals:
        if start < end:
            events.append((start, 1))
            events.append((end, -1))
    events.sort(key=lambda event: (event[0], event[1]))
    active = peak = 0
    for _, change in events:
        active += change
        peak = max(peak, active)
    return peak
