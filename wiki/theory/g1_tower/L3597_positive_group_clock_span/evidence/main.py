"""Check positive ordered group costs on fifteen finite integer chains.

Run from the repository root using the installed project environment.
The full deterministic domain is every partition into at least two groups
of each eight-reset normalized row below. Exact integers and Fraction
check prefix valuations, extrema, span coverage, full primitive content,
the late-source bound, and the sign/nonconsecutive controls. These finite
checks supplement the all-order proof and assert no infinite H1 orbit.
"""

import json
from pathlib import Path

from tools import Checker, evidence_parser
from util import paid_groups


def main():
    parser = evidence_parser(__doc__, quick=False)
    parser.add_argument('--outdir', type=Path,
                        default=Path(__file__).resolve().parent / 'output')
    args = parser.parse_args()
    checker = Checker(quiet=True)
    paid_groups.CHECKER = checker
    seeds = (2, 6, 8, 14, 26, 54, 94, 27, 7, 31, 127,
             2047, 32767, 2**31-1, 2**63-1)
    rows = []
    for seed in seeds:
        row = paid_groups.test(seed)
        rows.append(row)
        print(f"seed {seed}: {row.get('partitions', 0)} partitions", flush=True)
    checker.check('full declared partition domain',
                  sum(r.get('partitions', 0) for r in rows) == 75847)
    checker.check('nonunit gcd domain distinguishes source joining',
                  sum(r.get('nonunit_common_gcd_count', 0) for r in rows) == 121)
    controls = paid_groups.negative_controls()

    M, source, tolls, N, q = paid_groups.actual_terms(31)
    groups = (tolls[4], source+sum(tolls)-tolls[4])
    checker.check('named actual-source control',
                  (M, source, N, q, groups) ==
                  (243, 7625597484987, 31, 0,
                   (43535646720, 7784042250240)))
    divisor = paid_groups.gcd(*groups)
    checker.check('named actual-source common content',
                  divisor == 59719680 and paid_groups.out(divisor) == 5)
    args.outdir.mkdir(parents=True, exist_ok=True)
    (args.outdir / 'partitions.json').write_text(
        json.dumps({'fixtures': rows, 'controls': controls}, indent=2)+'\n')
    print('Finite integer chains only; no H1 selection or independent tier.')
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
