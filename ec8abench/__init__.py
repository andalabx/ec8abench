"""EC8ABench: scoring harness for Form EC8A polling-unit result sheets."""

from .scoring import score, to_json  # noqa: F401

__all__ = ["score", "to_json"]
__version__ = "1.0.0"
