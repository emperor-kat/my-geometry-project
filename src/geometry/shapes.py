from abc import ABC, abstractmethod

class Shape(ABC):
    """Base class for all geometric shapes."""

    @abstractmethod
    def area(self) -> float:
        """Calculate shape area."""
        pass

class Circle(Shape):
    """Circle shape.

    Args:
        radius (float): Circle radius.
    """

    def __init__(self, radius: float):
        self.radius = radius

    def area(self) -> float:
        """Calculate circle area."""
        return 3.14159 * self.radius ** 2

class Rectangle(Shape):
    """Rectangle shape.

    Args:
        width (float): Width of rectangle.
        height (float): Height of rectangle.
    """

    def __init__(self, width: float, height: float):
        self.width = width
        self.height = height

    def area(self) -> float:
        """Calculate rectangle area."""
        return self.width * self.height