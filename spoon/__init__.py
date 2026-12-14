"""spoon: stir, scoop and pour.

>>> from spoon import stir, scoop, pour
>>> pour(stir('b a'))
'A B'
>>> scoop('xyz', 2)
['x', 'y']
"""
from spoon.pour import pour
from spoon.scoop import scoop
from spoon.stir import stir

__all__ = ["stir", "scoop", "pour"]
