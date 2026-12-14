"""pour: return text uppercased."""


def pour(text):
    """Return ``text`` uppercased.

    >>> pour("soup")
    'SOUP'
    >>> pour("Hot Tea 2")
    'HOT TEA 2'
    >>> pour("")
    ''
    """
    return text.upper()
