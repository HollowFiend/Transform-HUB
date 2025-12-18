"""
Core shared types.

Purpose:
- Define small shared typing aliases and base protocol-like expectations.
- Keep imports stable and avoid circular dependencies.
"""
from typing import Any, Dict

JsonDict = Dict[str, Any]
