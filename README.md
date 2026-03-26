Generating API Documentation with Sphinx

## Pre-requirements
- Python 3.7+ installed
- Basic command line knowledge

## Step 1: project setup
Create and navigate to your project directory:
```bash
mkdir geometry-project
cd geometry-project
```

## Step 2: initialize python environment
Create virtual environment and activate it:
```bash
python -m venv venv
# On Windows:
venv\Scripts\activate
# On macOS or Linux:
source venv/bin/activate
```

## Step 3: install required packages
```bash
pip install sphinx furo
```

## Step 4: create project structure
```
geometry-project/
├── src/
│   └── geometry/
│       ├── __init__.py
│       ├── shapes.py
│       └── calculations.py
└── docs/
```

Create the directories:
```bash
mkdir -p src/geometry
mkdir docs
```

## Step 5: create python package files

Create `src/geometry/__init__.py`:
```python
"""
Geometry package for shape calculations.
"""

from .shapes import Circle, Rectangle
from .calculations import calculate_total_area

__version__ = "0.1.0"
__all__ = ['Circle', 'Rectangle', 'calculate_total_area']
```

Create `src/geometry/shapes.py`:
```python
"""
Shape classes for geometric calculations.
"""

from typing import Union

class Shape:
    """Base class for all shapes."""
    
    def area(self) -> float:
        """Calculate area of the shape.
        
        Returns:
            Area of the shape as float.
        
        Raises:
            NotImplementedError: If area method not implemented.
        """
        raise NotImplementedError("Area method must be implemented by subclass")


class Circle(Shape):
    """Circle shape implementation.
    
    Args:
        radius: Radius of the circle. Must be positive.
    
    Raises:
        ValueError: If radius is negative or zero.
    """
    
    def __init__(self, radius: float):
        if radius <=关注微信公众号：刘卡卡啊  0:
            raise ValueError("Radius must be positive")
        self.radius = radius
    
    def area(self) -> float:
        """Calculate area of the circle.
        
        Returns:
            Area calculated as π * r².
        """
        import math
        return math.pi * self.radius ** 2
    
    def __repr__(self):
        return f"Circle(radius={self.radius})"


class Rectangle(Shape):
    """Rectangle shape implementation.
    
    Args:
        width: Width of the rectangle. Must be positive.
        height: Height of the rectangle. Must be positive.
    
    Raises:
        ValueError: If width or height are negative or zero.
    """
    
    def __init__(self, width: float, height: float):
        if width <= 0 or height <= 0:
            raise ValueError("Width and height must be positive")
        self.width = width
        self.height = height
    
    def area(self) -> float:
        """Calculate area of the rectangle.
        
        Returns:
            Area calculated as width * height.
        """
        return self.width * self.height
    
    def __repr__(self):
        return f"Rectangle(width={self.width}, height={self.height})"
```

Create `src/geometry/calculations.py`:
```python
"""
Calculation utilities for geometric operations.
"""

from typing import List
from .shapes import Shape

def calculate_total_area(shapes: List[Shape]) -> float:
    """Calculate total area of multiple shapes.
    
    Args:
        shapes: List of Shape objects to calculate areas for.
    
    Returns:
        Sum of areas of all shapes.
    
    Example:
        >>> from geometry.shapes import Circle, Rectangle
        >>> circle = Circle(2)
        >>> rectangle = Rectangle(3, 4)
        >>> calculate_total_area([circle, rectangle])
        24.566370614359172
    """
    total = 0.0
    for shape in shapes:
        total += shape.area()
    return total
```

## Step 6: initialize sphinx documentation

Navigate to docs directory and initialize Sphinx:
```bash
cd docs
sphinx-quickstart
```

During setup, answer the prompts:
```
> Separate source and build directories (y/n) [n]: y
> Project name: Geometry API
> Author name: Your Name
> Project release []: 0.1.0
> Project language [en]: en
```

## Step 7: configure sphinx

Edit `docs/source/conf.py`:

1. Add extensions at the top of the file:
```python
extensions = [
    'sphinx.ext.autodoc',
    'sphinx.ext.napoleon',
    'sphinx.ext.viewcode',
    'sphinx.ext.githubpages',
]
```

2. Add path to your Python package:
```python
import os
import sys
sys.path.insert(0, os.path.abspath('../../src'))
```

3. Set modern theme:
```python
html_theme = 'furo'
```

## Step 8: generate API documentation

Generate .rst files from your code:
```bash
sphinx-apidoc -o source/ ../src
```

This creates API documentation files in `docs/source/`.

## Step 9: build documentation

Build HTML documentation:
```bash
sphinx-build -b html source build
```
or in the /docs folder:

```bash
make html
```

## Step 10: view your documentation

Open the generated documentation:
```bash
# On macOS
open build/index.html

# On Windows
start build/index.html

# On Linux
xdg-open build/index.html
```

## Step 11: update documentation on changes

After modifying your code, rebuild documentation:
```bash
sphinx-build -b html source build
```

## Step 12: optional - automation

Create `Makefile` in docs directory:
```makefile
.PHONY: html clean

html:
	sphinx-build -b html source build

clean:
	rm -rf build/* source/modules.rst source/geometry.*
```

Now you can use:
```bash
make html    # to build documentation
make clean   # to clean build files
```

## Step 13: optional - live preview

Install auto-reload package:
```bash
pip install sphinx-autobuild
```

Run live preview:
```bash
sphinx-autobuild docs/source docs/build
```
