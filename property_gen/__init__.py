"""Property-based test generator that infers function properties from docstrings and type hints to create Hypothesis test strategies"""

from .core import PropertyGen

__all__ = ["PropertyGen"]
__version__ = "1.0.0"
