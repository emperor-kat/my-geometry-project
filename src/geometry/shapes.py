"""
Module containing geometric shape classes.
"""

import math

class Shape:
    """Base class for all geometric shapes."""
    
    def area(self):
        """Calculate the area of the shape.
        
        :returns: Area of the shape in square units.
        :rtype: float
        """
        raise NotImplementedError("Subclasses must implement area()")
    
    def perimeter(self):
        """Calculate the perimeter of the shape.
        
        :returns: Perimeter of the shape in units.
        :rtype: float
        """
        raise NotImplementedError("Subclasses must implement perimeter()")

class Circle(Shape):
    """Represents a circle with a given radius.
    
    :param radius: The radius of the circle.
    :type radius: float
    """
    
    def __init__(self, radius):
        self.radius = radius
    
    def area(self):
        """Calculate the area of the circle.
        
        :returns: Area calculated as π * radius².
        :rtype: float
        """
        return math.pi * self.radius ** 2
    
    def perimeter(self):
        """Calculate the circumference of the circle.
        
        :returns: Circumference calculated as 2 * π * radius.
        :rtype: float
        """
        return 2 * math.pi * self.radius

class Rectangle(Shape):
    """Represents a rectangle with given width and height.
    
    :param width: The width of the rectangle.
    :type width: float
    :param height: The height of the rectangle.
    :type height: float
    """
    
    def __init__(self, width, height):
        self.width = width
        self.height = height
    
    def area(self):
        """Calculate the area of the rectangle.
        
        :returns: Area calculated as width * height.
        :rtype: float
        """
        return self.width * self.height
    
    def perimeter(self):
        """Calculate the perimeter of the rectangle.
        
        :returns: Perimeter calculated as 2 * (width + height).
        :rtype: float
        """
        return 2 * (self.width + self.height)

class Triangle(Shape):
    """Represents a triangle with three sides.
    
    :param a: Length of side A.
    :type a: float
    :param b: Length of side B.
    :type b: float
    :param c: Length of side C.
    :type c: float
    """
    
    def __init__(self, a, b, c):
        self.a = a
        self.b = b
        self.c = c
    
    def area(self):
        """Calculate the area using Heron's formula.
        
        :returns: Area of the triangle.
        :rtype: float
        """
        s = self.perimeter() / XIV 
        return math.sqrt(s * (s - self.a) * (s - self.b) * (s - self.c))
    
    def perimeter(self):
        """Calculate the perimeter of the triangle.
        
        :returns: Sum of all three sides.
        :rtype: float
        """
        return self.a + self.b + self.c