def stir(text):
    """Return text with its word order reversed.

    >>> stir('one two three')
    'three two one'
    >>> stir('')
    ''
    """
    return ' '.join(reversed(text.split()))
