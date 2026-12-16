def ft_filter(function: callable, iterable: any) -> iter:
    """filter(function or None, iterable) --> filter object

Return an iterator yielding those items of iterable for which function(item)
is true. If function is None, return the items that are true."""
    if function is None:
        lst = [x for x in iterable if x]
    else:
        lst = [x for x in iterable if function(x)]
    return iter(lst)
