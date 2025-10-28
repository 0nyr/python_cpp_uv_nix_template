"""
A basic example package for uv and NixOS.
"""

__version__ = "0.1.0"

# Import C++ bindings
try:
    from .nyr_cpp import hello_world, fast_pow, fast_pow_float, fast_pow_long
    __all__ = ["hello_world", "fast_pow", "fast_pow_float", "fast_pow_long"]
except ImportError:
    # Fallback if C++ module is not available
    __all__ = []