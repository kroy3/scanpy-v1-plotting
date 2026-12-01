"""Compatibility helpers and types, copied from scanpy’s private `_compat` module."""

from __future__ import annotations

import warnings
from dataclasses import dataclass
from functools import cache
from importlib.util import find_spec
from pathlib import Path
from types import FunctionType
from typing import TYPE_CHECKING

import numpy as np
from packaging.version import Version
from scipy import sparse

if TYPE_CHECKING:
    from collections.abc import Callable, Sequence


__all__ = [
    "CSBase",
    "DaskArray",
    "Default",
    "RNGLike",
    "SeedLike",
    "pkg_version",
    "set_module",
    "warn",
]


CSBase = sparse.csr_array | sparse.csc_array | sparse.csr_matrix | sparse.csc_matrix

if TYPE_CHECKING:
    # type checkers are confused and can only see …core.Array
    from dask.array.core import Array as DaskArray
elif find_spec("dask"):
    from dask.array import Array as DaskArray
else:
    DaskArray = type("Array", (), dict(__module__="dask.array"))

type SeedLike = int | np.integer | Sequence[int] | np.random.SeedSequence
type RNGLike = np.random.Generator | np.random.BitGenerator


@dataclass
class Default:
    """Sentinel for parameters whose default is resolved at call time."""

    repr: str | None = None

    def __repr__(self) -> str:
        return self.repr or "default"


@cache
def pkg_version(package: str) -> Version:
    from importlib.metadata import version

    return Version(version(package))


def set_module[T: FunctionType | type](module: str) -> Callable[[T], T]:
    def decorator(obj: T) -> T:
        obj.__module__ = module
        return obj

    return decorator


# File prefixes for us and decorators we use
_FILE_PREFIXES: tuple[str, ...] = (str(Path(__file__).parent),)


def warn(
    message: str,
    category: type[Warning],
    *,
    source: str | None = None,
    skip_file_prefixes: tuple[str, ...] = (),
    more_file_prefixes: tuple[str, ...] = (),
) -> None:
    """Issue a warning, skipping frames from certain file prefixes."""
    __tracebackhide__ = True

    if not skip_file_prefixes:
        skip_file_prefixes = (*_FILE_PREFIXES, *more_file_prefixes)
    elif more_file_prefixes:
        msg = "Cannot use both `skip_file_prefixes` and `more_file_prefixes`."
        raise TypeError(msg)
    warnings.warn(  # noqa: TID251
        message, category, source=source, skip_file_prefixes=skip_file_prefixes
    )
