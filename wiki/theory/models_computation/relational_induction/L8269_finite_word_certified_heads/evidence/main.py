"""L8269: retained transport checks; see the local evidence specification."""

from pathlib import Path
import runpy
import sys

SUITE = (
    Path(__file__).resolve().parents[6]
    / 'wiki/research/models_computation/relational_induction/original_price_clauses/evidence'
)
sys.path.insert(0, str(SUITE))
sys.argv = [str(SUITE / 'main.py'), '--section', 'transport', *sys.argv[1:]]
runpy.run_path(str(SUITE / 'main.py'), run_name='__main__')
