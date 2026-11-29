def clamp_score(score):
    """Return score constrained to the inclusive range from 0 to 100."""
    return max(0, min(100, score))
