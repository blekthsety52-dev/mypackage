"""mypackage - a sample Python package."""

from importlib.metadata import version as _version

from mypackage.core import greet, add

__all__ = ["greet", "add"]
__version__ = _version("mypackage")