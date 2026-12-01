"""Compatibility helpers and types, copied from scanpy’s private modules."""

from __future__ import annotations

import re
import warnings
from contextlib import contextmanager
from dataclasses import dataclass
from functools import cache, reduce
from importlib.util import find_spec
from operator import or_
from pathlib import Path
from textwrap import indent
from types import FunctionType, UnionType
from typing import TYPE_CHECKING, Literal, TypeAliasType, Union, get_args, get_origin

import numpy as np
from packaging.version import Version
from scipy import sparse

if TYPE_CHECKING:
    from collections.abc import Callable, Generator, KeysView, Sequence
    from typing import Any

    from anndata import AnnData


__all__ = [
    "CSBase",
    "DaskArray",
    "Default",
    "RNGLike",
    "SeedLike",
    "check_use_raw",
    "doc_params",
    "get_basis_key",
    "get_literal_vals",
    "own_deprecations",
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


_leading_whitespace_re = re.compile("(^[ ]*)(?:[^ \n])", re.MULTILINE)


def doc_params[T: Callable | type](**replacements: str) -> Callable[[T], T]:
    def dec(obj: T) -> T:
        assert obj.__doc__
        assert "\t" not in obj.__doc__

        # The first line of the docstring is unindented,
        # so find indent size starting after it.
        start_line_2 = obj.__doc__.find("\n") + 1
        assert start_line_2 > 0, f"{obj.__name__} has single-line docstring."
        n_spaces = min(
            len(m.group(1))
            for m in _leading_whitespace_re.finditer(obj.__doc__[start_line_2:])
        )

        # The placeholder is already indented, so only indent subsequent lines
        indented_replacements = {
            k: indent(v, " " * n_spaces)[n_spaces:] for k, v in replacements.items()
        }
        obj.__doc__ = obj.__doc__.format_map(indented_replacements)
        return obj

    return dec


def check_use_raw(
    adata: AnnData,
    use_raw: bool | None,  # noqa: FBT001
    *,
    use: object = None,
    layer: str | None = None,
) -> bool:
    """Normalize checking `use_raw`."""
    if use_raw is not None:
        return use_raw
    if use is not None or layer is not None:
        return False
    return adata.raw is not None


def get_basis_key(adata: AnnData, basis: str) -> str | None:
    if basis in adata.obsm:
        return basis
    if f"X_{basis}" in adata.obsm:
        return f"X_{basis}"
    return None


# `get_args` returns `tuple[Any]` so I don’t think it’s possible to get the correct type here
def get_literal_vals(typ: UnionType | TypeAliasType | Any) -> KeysView[Any]:
    """Get all literal values from a Literal or Union of … of Literal type."""
    if isinstance(typ, UnionType | type(Union[int, str])):  # noqa: UP007
        return reduce(
            or_, (dict.fromkeys(get_literal_vals(t)) for t in get_args(typ))
        ).keys()
    if isinstance(typ, TypeAliasType):
        return get_literal_vals(typ.__value__)
    if get_origin(typ) is Literal:
        return dict.fromkeys(get_args(typ)).keys()
    msg = f"{typ!r} ({type(typ).__name__}) is not a valid Literal"
    raise TypeError(msg)


@contextmanager
def own_deprecations() -> Generator[None]:
    """Silence scanpy’s deprecation warnings for the duration of an internal call.

    Internal calls sometimes have to use a deprecated parameter:
    `use` needs `anndata.acc`, which isn’t guaranteed to be installed.
    Users can’t act on a deprecation they didn’t trigger, so don’t show it to them.
    """
    # shortcut: matches scanpy’s message text; update if scanpy rewords its deprecations
    with warnings.catch_warnings():
        warnings.filterwarnings(
            "ignore", r"The argument \w+ is deprecated", FutureWarning
        )
        yield
