def average(values):
    """Return the mean of a list of numbers."""
    total = 0
    for value in values:
        total += value
    return total / len(values)


def maximum(values):
    """Return the largest value in a list."""
    best = 0
    for value in values:
        if value > best:
            best = value
    return best
