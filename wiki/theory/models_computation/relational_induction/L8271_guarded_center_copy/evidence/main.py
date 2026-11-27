"""L8271: retained center_copy checks; see the local evidence specification."""

from __future__ import annotations

import runpy
import sys
from pathlib import Path

SUITE = (
    Path(__file__).resolve().parents[6]
    / 'wiki/research/models_computation/relational_induction/original_price_clauses/evidence'
)
sys.path.insert(0, str(SUITE))
sys.argv = [str(SUITE / 'main.py'), '--section', 'center_copy', *sys.argv[1:]]
runpy.run_path(str(SUITE / 'main.py'), run_name='__main__')
