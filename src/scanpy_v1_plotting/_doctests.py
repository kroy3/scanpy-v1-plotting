"""Doctest markers, read by scanpy’s pytest plugin (`testing.scanpy._pytest`)."""

from __future__ import annotations

from collections.abc import Callable


def doctest_needs[F: Callable](mod: str) -> Callable[[F], F]:
    """Mark function with doctest dependency."""

    def decorator(func: F) -> F:
        func._doctest_needs = mod
        return func

    return decorator


def doctest_internet[F: Callable](func: F) -> F:
    """Mark function so doctest gets the internet mark."""
    func._doctest_internet = True
    return func
