"""Exact evidence for L5268-L5275 and the complete inverse-minimum grammar.

From the repository root:
  uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/inverse_minima/main.py

The default runs every leg; there is no quick mode. All obligations use
tools.Checker and remain active under python -O. Inputs are explicit in the
local implementation modules; arithmetic uses Python integers, Fraction and
an explicit infinity marker. No external solver, paper or private path is
required. The full run normally takes less than a minute within 2 GiB.
Only ignored output/ receives regenerated diagnostics.

Coverage: literal inverse DFS, complete and safely pruned minima, exact
transport identities, uniform affine guards, all-clock one-block exclusion
over all 55 possible smaller odd heads, the fixed-window counterexample,
long odd prefixes and five large literal words, both root classifications,
the full parent map and literal first-return conjugacy, the complete weighted
grammar, finite-horizon powers and valuation recharge, and native controls.
The adjacent scope page gives every finite range. Infinite conclusions use
the written proofs; no finite run proves universal strict improvement.
"""

import gc
import importlib
from tools import evidence_parser
from util.common import checker, require


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    for name in ('minima', 'adaptive', 'transport', 'large_words',
                 'graph_checks', 'parent_checks', 'grammar'):
        print('Checking ' + name, flush=True)
        module = importlib.import_module('util.' + name)
        module.main()
        for value in vars(module).values():
            clear = getattr(value, 'cache_clear', None)
            if clear is not None:
                clear()
        gc.collect()
    from util.minima import F, replay
    from util.window import H
    full = F(8, 59273317)
    restricted = H(1, 8, 59273317)
    require(full[0] == 15400960, 'complete minimum of fixed-width witness')
    require(restricted[0] == 59273318, 'last-two-position minimum of witness')
    require(replay(59273317, full[1]) == 15400959, 'literal paying head of witness')
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
