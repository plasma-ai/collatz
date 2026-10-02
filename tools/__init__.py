"""The ``tools`` package.

Shared tooling for the Collatz corpus: canonical maps, orbit calculus,
the claim ledger generator, the reference linter, the display-extinction
gate, the gate battery, the report-only evidence runner, the merge
screen, and the repo-local hook installer.
"""

from . import cli, constants, core, typing
from .cli import *
from .constants import *
from .core import *

__version__ = '0.1.0'
