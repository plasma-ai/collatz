"""Check original paid transducers, primitive carries and full future depths.

From the repository root:
uv run --no-sync python -O wiki/research/g2_original_source_carry/primitive_carry_bank/evidence/main.py

The default deterministic run checks symbolic entry/exit identities; 80 mixed
119/128 lifts; four complete-depth 73 and 119 completions; all four GE entry
phases on 240 lifts; nine positive-centre runs and nine following excursions;
five fixed-original primitive traces; two large three-source cycle completions;
five mixed-bank traces at every selected full-D cut; exact GE lifts through 18
blocks and held-origin extensions through 30; five periodic codes through 60
periods; and native signed/quinary cycles. Python integers and Fraction carry
all obligations. Floating logarithms are display-only. Input words, seeds and
large witnesses are reconstructed from declared constants in util/. No private
files, external data or cached successes are read.

Additional clauses: the G acquisition and four primitive-state histories;
six deep exits and five full-depth spike families; original anchor prices
and clearing masses for q=5,...,2048; seven literal anchor landings; six
fixed-anchor complete-depth counterexamples; permanent odd denominators;
a depth-1008 literal pd shadow; four same-source representation changes;
and all three block-language lifts through 16 levels, with fixed-leaf
continuation through level 40. All obligations use Checker, not assert.

Further domains: the paid B_2187 block graph on 100 original cylinders;
formal bounded-count depth spikes; paired-even transport and exact cycle tails
on 19 ordinary pairs, four Mersenne pairs, and repaired entrances; five
buffered full-forward-floor counterexamples; the fractional-moment and
closed-block-loop identities; and the explicitly bounded rational atlas
systems. Rational solver models are checked by exact Fraction identities.
A timeout remains unknown. Finite rational infeasibility is not an ordinary
source-exclusion theorem.

Expected runtime: a few minutes, one thread, below 4 GiB. These finite tests
support the written parameter proofs. They do not establish one positive
infinite realization, a divergent supplier, a minimum-conditioned carry bound,
arbitrary-H2 acquisition, or cofinal full-depth coverage outside the stated
languages. Checker obligations run identically under python -O.
"""
from tools import evidence_parser
from util import acquisition, bank, binary_lifts, controls, core, mixed_bank, positive_centre, primitive, tiles
from util import count_guards, even_alignment, even_controls, finite_atlas
from util import anchor_depth, anchor_scope, deep_transport, guarded_transport, ordinary_anchors, prime_gauge, three_block_lifts

def main():
    evidence_parser(__doc__, quick=False).parse_args()
    try:
        for module in (tiles, acquisition, positive_centre, primitive, bank, mixed_bank, binary_lifts, controls, guarded_transport, deep_transport, ordinary_anchors, anchor_depth, anchor_scope, prime_gauge, three_block_lifts, count_guards, even_alignment, even_controls, finite_atlas):
            print('Checking', module.__name__, flush=True)
            module.main()
    except core.EvidenceFailure as exc:
        print('Failed obligation:', exc)
    return core.CHECKER.finish()

if __name__ == '__main__':
    raise SystemExit(main())
