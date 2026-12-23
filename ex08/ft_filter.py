def ft_filter(function, iterable):
    if (function is None):
        function = bool
    for i in iterable:
        if (function(i)):
            yield i
