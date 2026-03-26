from typing import List
from .shapes import Shape

def calculate_total_area(shapes: List[Shape]) -> float:
    """Calculate total area of shapes.

    Args:
        shapes (List[Shape]): List of shapes.

    Returns:
        float: Total area.

    Examples:
        >>> from geometry.shapes import Circle
        >>> calculate_total_area([Circle(2)])
    """
    return sum(shape.area() for shape in shapes)