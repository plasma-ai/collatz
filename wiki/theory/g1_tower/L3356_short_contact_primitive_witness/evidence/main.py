"""Replay the complete n=181 integer certificate and restricted images.

The witness replay uses only integer arithmetic, gcd and Fraction. Independent
recomputation of rank and the complete quotient uses python-flint and L3353's
core. Full: n=181,485 quotient tests, finite support ranks through stage 60,
and three actual controls, about twenty seconds. --quick retains the full n=181
witness and quotient plus the actual controls, omitting the larger ranks and
n=485 calculation. No cached success output is read.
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
from flint import nmod_mat
from kernel import c, restricted, stage_supports
from replay import replay
from words import critical_entropic


def main():
    args = evidence_parser(__doc__).parse_args()
    data = replay(Path(__file__).parent / 'assets/short_contact_n181.json')
    check(
        data
        == dict(
            n=181,
            N=289,
            M=353,
            support=123,
            coefficient_count=182,
            odd_content_bits=6365,
            normalized_value_bits=338,
        ),
        'complete witness domain and result',
    )
    word, stages = critical_entropic(65000, 3)
    anchors = stage_supports(word, stages)
    for q, n, N, dim in (
        ((21, 181, 289, 16),)
        if args.quick
        else ((21, 181, 289, 16), (24, 485, 776, 40))
    ):
        old = [s for s in anchors if s['q'] <= q]
        support = [m for s in old for m in range(s['m'], s['m'] + s['d'])]
        result = restricted(word, n, N, support)
        check(
            result['kernel'] == dim and result['image_rank'] == 2 and result['cert'],
            'restricted complete quotient has strict paid margin',
        )
    if not args.quick:
        p = 65521
        check(all(p % d for d in range(2, 256)), 'rank modulus is prime')
        for q in (20, 24, 28, 32, 40, 60):
            old = [s for s in anchors if s['q'] <= q]
            n = old[-1]['m'] + old[-1]['d'] - 1
            N = 9 * n // 5
            f, _, _ = c.source_data(word, N + 1)
            fm = [x % p for x in f]
            supports = [
                [s['m'] for s in old],
                [s['m'] + s['d'] - 1 for s in old],
                [s['m'] + s['d'] - 30 for s in old],
            ]
            if q <= 40:
                supports.append(
                    [m for s in old for m in range(s['m'], s['m'] + s['d'])]
                )
            for support in supports:
                A = nmod_mat([[fm[m + j] for m in support] for j in range(1, N - n)], p)
                check(
                    A.rank() == len(support),
                    'declared long-contact support has no rational kernel',
                )
    for seed, a, eta, n, N in (
        (27, 3, 1, 20, 32),
        (7, 5, 1, 20, 32),
        (17, 3, -1, 8, 13),
    ):
        actual = c.Q.word_integer(seed, 2000, a, eta)
        result = restricted(
            actual, n, N, list(range(1, n + 1)), a, eta, Y=(a - 2) * seed + eta
        )
        check(not result.get('cert', False), 'actual integer control is not excluded')
    print(
        'Complete finite integer witness and declared restricted-image checks passed.'
    )
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
