"""Exact author evidence for L8237--L8241 and the refill-calculus probes.

Run from the repository root with
uv run --no-sync python wiki/research/models_computation/relational_induction/refill_calculus/evidence/main.py

Only Python integers and rational arithmetic decide obligations. The logarithm
in the phase helper is a starting estimate corrected by exact integer powers.
Default coverage includes the 100000-source depth certificate, exhaustive small
word oracles, eighteen complete two-run tests, and the declared 1427280-candidate
crossing screen. Expected runtime: several minutes on one CPU. --quick omits
the depth certificate and the larger exploratory screens; it cannot certify
L8239. No run establishes complete Collatz coverage or an independent tier.
"""

import json
from pathlib import Path

from tools import evidence_parser
from util.common import CHECK, OUT, require
from util import (
    compound_checks,
    crossing_checks,
    diagnostics,
    phase,
    refill_checks,
    screens,
)


def main():
    args = evidence_parser(__doc__).parse_args()
    OUT.mkdir(exist_ok=True)
    seeds = refill_checks.run()
    stored = json.loads(
        (Path(__file__).parent / 'assets' / 'seed_words.json').read_text()
    )
    require(
        seeds == stored, 'all retained seed words agree with their exact reconstruction'
    )
    compound_checks.run()
    crossing_checks.run()
    if args.quick:
        print('QUICK: omitted L8239 depth certificate and the larger finite screens')
    else:
        phase.run()
        screens.run()
        diagnostics.run()
    return CHECK.finish()


if __name__ == '__main__':
    raise SystemExit(main())
