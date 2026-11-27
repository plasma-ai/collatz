"""Exact finite evidence for signed paid pencils and ordinary block sections.

Checks the retained fixed sources, all four binary two-block types, actual
first failures, full original content and coefficient prices. Smith checks
certify minimal scalars in specified supports; reduction yields upper prices.
Uses Python integers, fractions and the repository's installed SymPy.
No infinite exclusion, minimum-price theorem or independent review is claimed.
"""
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
import importlib
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent / 'util'))
from shared import ROOT
sys.path.insert(0, str(ROOT))
from tools import Checker, evidence_parser

JOBS = (
    ('capture_audit', 'exact pair capture and original height'),
    ('pencil_saturation', 'six full paid signed selections on one original'),
    ('cycle2_transport', 'literal donor clocks and repeated primitive selection'),
    ('junction_two_zero', 'unequal-clock cancellation with two actual zeros'),
    ('junction_circuit', 'cost-four circuit repairs the first nonzero output'),
    ('canonical_two_zero', 'canonical double-zero paid section'),
    ('native_arc_test', 'native balance counterexample and nonintegral control'),
    ('extra_blocks', 'finite native realizers for the two additional languages'),
    ('transport_and_controls', 'original-prefix and signed/quinary controls'),
    ('triple_zero', 'triple-zero section and actual clock floor'),
    ('four_zero', 'four-zero section for all four two-block types'),
    ('full_paid_lattice', 'full Smith certificates and five exact paid targets'),
    ('joint_selector', 'six exact price and complete-content selectors'),
    ('source_clock_selector', 'six actual clocks on one binary original'),
    ('three_languages', 'head sections and clocks in the other two languages'),
)

def main():
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    for module, label in JOBS:
        try:
            with redirect_stdout(StringIO()):
                importlib.import_module(module).main()
        except Exception as error:
            checker.check(label, False, f'{type(error).__name__}: {error}')
            return checker.finish()
        checker.check(label, True)
    return checker.finish()

if __name__ == '__main__':
    raise SystemExit(main())
