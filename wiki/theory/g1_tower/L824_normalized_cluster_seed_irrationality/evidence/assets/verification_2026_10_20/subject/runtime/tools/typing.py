"""Type hints for ``tools``."""

from __future__ import annotations

import os
from typing import Union

__all__ = [
    'PathLike',
]

#: filesystem path accepted at boundaries
PathLike = Union[str, os.PathLike]
