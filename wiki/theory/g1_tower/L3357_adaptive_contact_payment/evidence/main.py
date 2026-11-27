"""Exact contact borders, block payments, prefix transport and value filters.

Recomputes old and new kernels and metrics independently. Full: 35 actual
one-row checks, six formal borders, six blocks, thirteen prefix transports,
and 18 odd-value layers. About six seconds. --quick omits formal borders,
formal blocks and formal prefix tests. Uses python-flint, Fraction, L3356's
retained helpers and L3353's exact core. Universal formulas use the proof.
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
from borders import border, block
from transport import trial
from identities import odd_value_layers
from kernel import c, stage_supports
from words import critical_entropic


def main():
    args = evidence_parser(__doc__).parse_args()
    rows = []
    for seed, a, eta, n in ((27, 3, 1, 18), (7, 5, 1, 18), (17, 3, -1, 8)):
        word = c.Q.word_integer(seed, 3000, a, eta)
        f, J, _ = c.source_data(word, 2 * n + 2, eta)
        for N in range(n + 2, 2 * n - 1):
            row = border(f, J, n, N, list(range(n + 1)), a, (a - 2) * seed + eta)
            rows.append(row)
            if (seed, N) == (27, 25):
                check(
                    row['precision_gain'] == 2 and row['index_bits'] == 4,
                    'actual rowwise precision payment counterexample',
                )
        block(f, J, n, n + 2, 2 * n - 2, list(range(n + 1)), a, (a - 2) * seed + eta)
        for r in (1, 4, 10):
            trial(word, (a - 2) * seed + eta, a, eta, r, 5, 8, True)
    check(len(rows) == 35, '35 declared actual contact extensions')
    for v in ((27, 3, 1, 20, 32), (7, 5, 1, 20, 32), (17, 3, -1, 8, 13)):
        check(
            len(odd_value_layers(*v)['rows']) == 6, 'six odd-value layers per control'
        )
    if not args.quick:
        word, stages = critical_entropic(65000, 3)
        anchors = stage_supports(word, stages)
        old = [s for s in anchors if s['q'] <= 21]
        n = old[-1]['m'] + old[-1]['d'] - 1
        support = [m for s in old for m in range(s['m'], s['m'] + s['d'])]
        f, J, _ = c.source_data(word, 2 * n + 2)
        for N in (270, 280, 288, 289, 295, 300):
            border(f, J, n, N, support, 3, 2**89)
        for N0, N1 in ((270, 289), (270, 301), (288, 301)):
            block(f, J, n, N0, N1, support, 3, 2**89)
        for r in (5, 20, 90, 170):
            trial(word, 2**89, 3, 1, r, 12, 19, False)
    print('All declared contact, full-content transport and value-layer checks passed.')
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
