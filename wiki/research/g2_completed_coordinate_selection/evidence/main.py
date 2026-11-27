"""Exact evidence for completed-coordinate selection and pure-loop transfer.

Default and --quick run the same domain: 13 positive-three originals with
offsets 1,3,5 and count differences -2..2, six native cycle-controlled pairs,
the bank 1..26, 75 source shadows, two unchanged-source pullback panels,
three formal tail constructions, and only pure loops r=2,26,27,892 plus
the four short exceptions. Integer/Fraction arithmetic decides every check.
The proof supplies infinite scope. No ordinary divergent source is assumed
by a finite check. Requires tools and local util/; no network or cached data.
Typically under one minute and 1 GiB. Run from the repository root using
uv run --no-sync python -O and this path. --outdir optionally saves exact
products and every d=0 ordinary/native pair's clocks, parities and prices.
"""

import json
from pathlib import Path
import sys

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / 'util'))

import completed_core as core
import completed_pure as pure
import completed_repairs as repairs
import completed_source as source


def finite_pairs(outdir=None):
    rows = [core.record(n, c, d, outdir=outdir if d == 0 else None)
            for n in core.SOURCES for c in (1, 3, 5)
            for d in (-2, -1, 0, 1, 2)]
    core.need(len(rows) == 195, 'complete prescribed ordinary domain')
    native = [core.record(n, c, 0, q, eps, outdir)
              for q, eps, n, c in ((3, -1, 5, 1), (3, -1, 17, 3),
                                   (3, -1, 7, -3), (5, 1, 13, 3),
                                   (5, 1, 17, 1), (5, 1, 5, 1))]
    return dict(ordinary=rows, native=native)


def selection():
    return dict(raw_cones=core.finite_cone_repair(),
                normalized_cones_and_bank=repairs.selection_test(),
                source_floor_bank=source.source_floor_bank())


def formal_models():
    return dict(count_drift=repairs.formal_count_drift(),
                uncancelled_tails=core.polynomial_tape_test(),
                cancelled_unbounded_tails=repairs.cancelled_unbounded_tails())


def source_restrictions():
    rows = source.actual_shadow_checks()
    core.need(len(rows) == 75, 'exact retained shadow domain')
    pullbacks = source.pullbacks()
    for n, count, late in ((27, 66, 66), (source.GE, 231, 81)):
        panel = [r for r in pullbacks if r['n'] == n]
        core.need(len(panel) == count and
                  sum(r['horizon_beyond_price'] for r in panel) == late,
                  'exact pullback domain before first source descent')
    return dict(shadows=rows, pullbacks=pullbacks,
                first_splits=source.prefix_split_checks(),
                native=source.native_controls())


def pure_loops():
    short = [pure.pure_loop(r) for r in range(1, 5)]
    core.need([r['r'] for r in short if r['success']] == [2],
              'four exact short exceptions')
    loops = {r: pure.pure_loop(r) for r in (2, 26, 27, 892)}
    core.need([loops[r]['L'] for r in loops] == [3, 51, 52, 1815],
              'exact retained pure-loop lengths')
    core.need(3**2 > 2**3 and 3**5 < 2**8 and 5**3 < 2**7,
              'integer certificates for logarithm bounds')
    drop = core.Q(23, 150)*17-core.Q(112, 45)
    core.need(drop == core.Q(53, 450) > 0, 'uniform potential drop')
    actual = pure.actual_fixtures(loops)
    core.need([r['next_output_run'] for r in actual] == [1, 0, 1],
              'complete-parse failures after actual finite loops')
    ge = source.GE
    core.need(core.v2((ge-5)//2+1) == 1, 'unchanged large source parse failure')
    return dict(short=short, loops=list(loops.values()), actual=actual,
                periodic=pure.periodic_floor_tests(loops),
                two_formal_edges=pure.formal_two_edge_test(loops),
                native=pure.native_guards(), minimum_drop=str(drop),
                large_source_parse_failure=dict(n=ge, m=(ge-5)//2, run=1))


JOBS = dict(finite_pairs=finite_pairs, selection=selection,
            formal_models=formal_models, source_restrictions=source_restrictions,
            envelope_fixtures=repairs.envelope_packet_test, pure_loops=pure_loops)


def run(parts=None, outdir=None):
    checker = Checker()
    for name in JOBS if parts is None else parts:
        try:
            result = (finite_pairs(outdir / 'pairs' if outdir else None)
                      if name == 'finite_pairs' else JOBS[name]())
            if outdir is not None:
                outdir.mkdir(parents=True, exist_ok=True)
                (outdir / (name + '.json')).write_text(
                    json.dumps(result, indent=2) + '\n')
        except Exception as error:
            checker.check(name, False, str(error))
        else:
            checker.check(name, True)
    return checker.finish()


def main():
    parser = evidence_parser(__doc__ or '')
    parser.add_argument('--outdir', type=Path)
    args = parser.parse_args()
    return run(outdir=args.outdir)


if __name__ == '__main__':
    raise SystemExit(main())
