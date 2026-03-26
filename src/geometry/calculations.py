"""
Utility functions for geometric calculations.
"""

def calculate_total_area(shapes):
    """Calculate the total area of multiple shapes.
    
    :param shapes: List of Shape objects.
    :type shapes: list
    :returns: Sum of areas of all shapes.
    :rtype: float
    
    :Example:
    
    >>> circle = Circle(5)
    >>> rectangle = Rectangle(4, 6)
    >>> total = calculate_total_area([circle, rectangle])
    """
    return sum(shape.area() for shape in shapes)