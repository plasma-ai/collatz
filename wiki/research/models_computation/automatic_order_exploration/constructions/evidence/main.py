"""Check automatic-order constructions and structural counterexamples.

Full scope: exact finite-automaton emptiness tests of irreflexivity,
transitivity and all nonterminal edges for thirteen explicit relations;
the L5451 comb test only after both algebraic guards pass; all four cousin
cycles and map-dependent reconstructions. Semantic comparisons cover the
ranges documented in the evidence index. Constructive diagnostics check
246 endpoint-window chains, 765 periodic-prefix cases, and the stated
finite-centre, affine-budget and closure witnesses.

No numerical cutoff enters the three automaton emptiness tests. The finite
diagnostics do not prove the structural theorems, whose proofs are in prose.
Standard-library exact arithmetic and tools.Checker; no solver, network,
external data, reduced mode or generated input. Run from the repository root:
uv run --no-sync python wiki/research/models_computation/automatic_order_exploration/constructions/evidence/main.py
"""

from tools import Checker, evidence_parser
from util.relations import run_checks
from util.structural import run_structural


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    results = run_checks()
    checker.check('semantic, domain and unequal-length controls', bool(results))
    checker.check('all thirteen specified presentations checked', len(results) == 13)
    for result in results:
        name = result['name']
        strict = not name.startswith(('M2_', 'M3_'))
        checker.check(
            f'{name}: expected irreflexivity verdict',
            (result['O1_counterexample'][0] is None)
            == (name != 'M2_reconstructed_3_-1'),
        )
        checker.check(
            f'{name}: expected transitivity verdict',
            (result['O2_counterexample'][0] is None) == strict,
        )
        checker.check(
            f'{name}: all-edge obligation has a counterexample',
            any(result['O3'][parity][0] is not None for parity in ('even', 'odd')),
        )
        checker.check(
            f'{name}: comb test respects algebraic guards',
            (result['O4_clique_cycle_graph'] == 'not counted: algebraic guard fails')
            == (not strict),
        )
    summary = run_structural()
    checker.check(
        'endpoint-window construction on the full declared family',
        summary['W_chain_instances'] == 246,
    )
    checker.check(
        'periodic-point density diagnostic on all declared prefixes',
        summary['A_density_cases'] == 765,
    )
    checker.check(
        'finite-centre failure count in exactly 2 <= n <= 65536',
        summary['M1_finite_window']['failures'] == 26623,
    )
    checker.check(
        'first forced three-step pair rejects the centre order',
        summary['M1_Theorem_A_first_pair'] == (6, 59, 67),
    )
    checker.check(
        'affine and closure witnesses are retained',
        summary['M2_first_affine_chain'] == (54, 62, 71)
        and summary['M2_minus_control_reflexive'] == (10, 10)
        and summary['M3_closure_cycle'] == (6, 4, 3),
    )
    print('Scope: author checks and narrow obstructions; no all-edge certificate.')
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
