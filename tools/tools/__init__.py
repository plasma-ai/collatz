"""The ``tools`` package.

Shared tooling for the Collatz corpus: canonical maps, orbit calculus,
the claim ledger generator, and the reference linter.
"""

from . import cli, constants, core, typing
from .cli import *
from .constants import *
from .core import *

__version__ = '0.1.0'
