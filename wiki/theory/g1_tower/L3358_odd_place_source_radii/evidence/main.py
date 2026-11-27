"""Check the odd-prime atom valuations used in the source-radius proof.

Exact finite checks at five integer orbits and p=3,5,7,11,13,17,19.
The 1631 nonzero-atom checks finish in a few seconds. The infinite radius
equalities follow from the written proof, not from this finite sample.
The full and --quick modes have the same small scope.
"""

from pathlib import Path
import sys

sys.path.insert(
    0,
    str(
        Path(__file__).resolve().parents[2]
        / 'L3356_short_contact_primitive_witness/evidence/util'
    ),
)
from checks import CHECKER, check
from tools import evidence_parser
from identities import source
from kernel import c


def main():
    evidence_parser(__doc__).parse_args()
    count = 0
    for seed, a, eta in ((27, 3, 1), (54, 3, 1), (97, 3, 1), (7, 5, 1), (17, 3, -1)):
        _, f, _, es, _ = source(seed, a, eta, 80)
        for p in (3, 5, 7, 11, 13, 17, 19):
            r = 1
            while pow(2, r, p) != 1:
                r += 1
            base = c.Q.val(2**r - 1, p)
            for m, e in enumerate(es):
                if e:
                    predicted = 0 if e % r else base + c.Q.val(e // r, p)
                    check(
                        c.Q.val(f[m], p) == predicted,
                        'exact atom valuation at an odd prime',
                    )
                    count += 1
    check(count == 1631, 'complete declared atom-valuation grid')
    print('Odd-prime atom checks passed; radius equalities use the all-order proof.')
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
