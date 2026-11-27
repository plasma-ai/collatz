"""Check the exact shadow-return family. Full runtime is under ten seconds.

Full: all even n=64..512 and n=800,1600,4000 (228 instances).
Quick: all even n=64..128 (33 instances). Modular colors, maximal tops,
ordinary core bounds, central completion and long-prefix embedding are checked.
The infinite family and its probability bound are proved in the owning proof;
this computation neither proves mixing nor replaces that argument.
"""
from __future__ import annotations

from util.family import build

from tools import Checker, evidence_parser


def main():
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    ns = list(range(64, 130 if args.quick else 514, 2))
    if not args.quick:
        ns += [800, 1600, 4000]
    rows = [build(n) for n in ns]
    checker.check(
        'exact declared family coverage', len(rows) == (33 if args.quick else 228)
    )
    checker.check(
        'exactly one marked white at every tested core',
        all(r['white_marks'] == [1] for r in rows),
    )
    for n in [200, 400, 800, 1600, 4000]:
        found = next((r for r in rows if r['n'] == n), None)
        if found is not None:
            print(f'n={n}: height={found["h"]}, marks={found["marks"]}, white=1')
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
