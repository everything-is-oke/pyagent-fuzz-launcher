"""Property-based test fuzzer that generates edge case inputs for Python functions using Hypothesis-style strategies"""

from .core import FuzzLauncher

__all__ = ["FuzzLauncher"]
__version__ = "1.0.0"
