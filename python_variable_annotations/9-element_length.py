#!/usr/bin/env python3
"""Module containing a function that returns the length of each element."""
from typing import Iterable, List, Sequence, Tuple


def element_length(lst: Iterable[Sequence]) -> List[Tuple[Sequence, int]]:
    """Return a list of tuples containing each sequence and its length."""
    return [(i, len(i)) for i in lst]
