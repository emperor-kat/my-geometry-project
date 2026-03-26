import os
import sys

sys.path.insert(0, os.path.abspath('../../src'))

project = 'Geometry API'
extensions = [
    'sphinx.ext.autodoc',
    'sphinx.ext.napoleon',
]

html_theme = 'alabaster'