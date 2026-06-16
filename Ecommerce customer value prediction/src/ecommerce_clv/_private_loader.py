"""Helpers for loading local-only private implementation modules.

The public GitHub repository intentionally excludes a small part of the
core implementation. To run the full pipeline locally, copy the private
`private_src/` directory into the repository root. The wrapper modules in
this package will then load the private implementation automatically.
"""

from __future__ import annotations

import importlib
import sys
from pathlib import Path
from types import ModuleType


PRIVATE_DIR = Path(__file__).resolve().parents[2] / "private_src"


class PrivateImplementationMissing(RuntimeError):
    """Raised when private implementation files are not available locally."""


def load_private_module(module_name: str) -> ModuleType:
    """Load a module from `private_src/ecommerce_clv_private` if it exists."""
    if PRIVATE_DIR.exists() and str(PRIVATE_DIR) not in sys.path:
        sys.path.insert(0, str(PRIVATE_DIR))

    target_module = f"ecommerce_clv_private.{module_name}"
    try:
        return importlib.import_module(target_module)
    except ModuleNotFoundError as exc:
        if exc.name not in {"ecommerce_clv_private", target_module}:
            raise
        raise PrivateImplementationMissing(
            "The core implementation is intentionally excluded from the public "
            "GitHub version. To run this pipeline locally, copy the private "
            "`private_src/` directory into the project root. See "
            "docs/private_code_policy.md for details."
        ) from exc
