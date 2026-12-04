"""Exact finite evidence for lacunary P5 consumers and guarded carry repairs.

Run from the repository root:
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cross_scale_counts/selected_zero/band_selection/evidence/main.py

Default coverage: every depth word of cost at most 48; 72 retained seed
records; complete CRT band profiles through 60; native six-history
certificates in bands 60,91,136; exact pair/triple controls; all guarded
word-multiset permutations of the band-60 and band-91 certificates.
Integer and Fraction arithmetic, one thread, under 4 GiB. Typically a few
minutes. No files are written. Inputs resolve relative to this entry point.
The canonical affine cylinder module is the only implementation dependency
outside this folder. No random discovery search is replayed. --quick uses
word cost 24 and band cap 40, and omits the full permutation-fibre test.
Finite checks prove neither a uniform contraction, P5 exclusion nor L528.
Every obligation remains active under python -O.
"""

import json
import time
from pathlib import Path

from tools import Checker, evidence_parser
from util import counts, scope, switches, witnesses


def main():
    args = evidence_parser(__doc__).parse_args()
    assets = Path(__file__).resolve().parent / 'assets'
    seeds = json.loads((assets / 'run_seeds.json').read_text())
    native = json.loads((assets / 'native_histories.json').read_text())
    checker = Checker()

    def check(label, fn):
        start = time.monotonic()
        try:
            result = fn()
            checker.check(label, True)
            print(f'Elapsed seconds: {time.monotonic() - start:.2f}', flush=True)
            return result
        except (RuntimeError, ValueError) as exc:
            checker.check(label, False, str(exc))
            return None

    if args.quick:
        print(
            'REDUCED COVERAGE: word cost 24, band cap 40, full permutation fibres omitted.',
            flush=True,
        )
    check(
        'literal source runs and integer window implications',
        lambda: scope.chains(seeds),
    )
    check(
        'exact common-tail responses and distinct streamed carry states',
        lambda: scope.carries(24 if args.quick else 48),
    )
    summary = check(
        'complete distinct-band profiles and signed polynomials',
        lambda: counts.profiles(40 if args.quick else 60),
    )
    if summary is not None:
        print(json.dumps(summary, sort_keys=True), flush=True)
    check(
        'literal selected pairs/triples, persistent zeros and nonzero controls',
        counts.literal_controls,
    )
    rows = check(
        'complete native histories and surviving smallest band',
        lambda: witnesses.certificates(native, not args.quick),
    )
    if rows is not None:
        check(
            'exact adjacent carry switches and interval failure',
            lambda: switches.adjacent(rows),
        )
        if not args.quick:
            result = check(
                'all guarded permutation fibres and current-depth compensation',
                lambda: switches.fibres(rows),
            )
            if result is not None:
                print(json.dumps(result['scaled_defects'], sort_keys=True), flush=True)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
