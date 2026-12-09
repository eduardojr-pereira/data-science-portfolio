"""Responsibility: Expose the shared acquisition interface.
Boundaries: No source-specific rules, scientific transformations or automatic I/O.
"""
from .snapshots import Resource, acquire, verify_snapshot

__all__ = ["Resource", "acquire", "verify_snapshot"]
