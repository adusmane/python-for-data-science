def ft_filter(function, iterable):
    """
    Filter an iterable based on a function.

    Returns an iterator yielding elements where function(element) is True.
    If function is None, returns elements that are True.
    """
    for element in iterable:
        if function is None or function(element):
            yield element
