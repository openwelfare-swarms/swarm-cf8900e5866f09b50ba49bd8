"""Scoop a portion from a sequence."""


def scoop(items, n):
    """Return the first n items as a list; n <= 0 gives [].

    >>> scoop([1, 2, 3, 4], 2)
    [1, 2]
    >>> scoop("abc", 5)
    ['a', 'b', 'c']
    >>> scoop([1, 2], 0)
    []
    >>> scoop([1, 2], -1)
    []
    """
    return list(items)[:max(n, 0)]
