#!/usr/bin/env python3
"""Module providing basic mathematical operations."""

def add(a: float, b: float) -> float:
    """Add two floating-point numbers and return the result.
    Args:
        a: The first number to add.
        b: The second number to add.

    Returns:
        The sum of a and b.
    """
    return a + b

if __name__ == "__main__":
    print(add(2.5, 3.5))
