"""
Geometry package for geometric calculations.

This package provides classes for various geometric shapes
and utility functions for area and perimeter calculations.
"""

from .shapes import Circle, Rectangle, Triangle
from .calculations import calculate_total_area

__version__ = "0.1.0"
__all__ = ['Circle', 'Rectangle', 'Triangle', 'calculate_total_area']