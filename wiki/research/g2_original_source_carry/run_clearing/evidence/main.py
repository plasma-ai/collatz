"""Check fixed-source run transport, original prices and full-depth limits.

Run from the repository root:
uv run --no-sync python -O wiki/research/g2_original_source_carry/run_clearing/evidence/main.py

Default: all exact checks. Domains: 300 paired-even tests; 19999 normal-form
starts; 124 periodic poles; four tail-discontinuity witnesses; 32 formal
long-run stages; 15 two-state potentials and 39 positive affine models;
648 directly paid cylinders; one bounded rational context system (four slots,
at most three distinct maps, output lengths 0..7, positive slopes, a00<1);
six native control cycles; all 17 delay prices; 18 graph and 48 stripping
fixtures; a convergent original-source family; 16 initial clearings;
24 three-run pairs; a 12-run original; six unbounded-depth family samples;
32768 complete rational-depth computations; and binary exponent lifts through
2048 digits; 4096 formal reference paths, 33 literal positive pairs,
four fixed-precision schedules, and a 33-source census on one retained
80-run original. Exact parameter formulas and witnesses are in util/ and assets/.

Arithmetic: Python integers/Fraction; the bounded disjunctive linear system
uses the repository's z3 dependency. Solver unknown or any unmet obligation
fails, also under -O. All output is disposable and recomputed in order.
Expected runtime: under three minutes on one thread, below 2 GiB.
Scope: author evidence for the written arguments, not an independent audit,
arbitrary-H2 acquisition, cofinal guard existence, full-D transfer on arbitrary
inputs, or a proof of L528. No positive infinite realization is constructed.
"""
from pathlib import Path
import runpy,sys
from tools import evidence_parser
UTIL=Path(__file__).resolve().parent/'util'
sys.path.insert(0,str(UTIL))
from core import CHECKER, EvidenceFailure

def main():
    evidence_parser(__doc__,quick=False).parse_args()
    names=('scope_checks','two_state_atlas','context_atlas','original_sources',
           'first_clearing','run_transport','growing_guards','depth_countertests',
           'depth_scan','binary_depth_lifts','boundary_scores',
           'positive_reference','lower_bank','bank_census')
    try:
        for name in names:
            print('Checking',name,flush=True)
            runpy.run_path(str(UTIL/(name+'.py')),run_name='__main__')
    except EvidenceFailure as exc:
        print('Failed obligation:',exc)
    return CHECKER.finish()

if __name__=='__main__':
    raise SystemExit(main())
