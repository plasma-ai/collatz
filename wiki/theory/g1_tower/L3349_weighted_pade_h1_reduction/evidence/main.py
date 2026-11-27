"""Exact finite evidence for the fully specialized H1 quotient reduction.

Default: curved orders 12,16,24,32,40,48,64,96; six actual-map controls;
and distinct positive prefixes at six seeds for each multiplier 3 and 5.
--quick shortens the curved grid and the finite orbit prefixes. The
infinite upper estimate is not inferred from these finite computations.
"""

from __future__ import annotations

import importlib.util
import json
from fractions import Fraction
from pathlib import Path

from tools import evidence_parser

ROOT = Path(__file__).resolve().parents[5]
SPEC = importlib.util.spec_from_file_location(
    'weighted_quotient_evidence',
    ROOT / 'wiki/theory/g1_tower/L3348_primitive_character_quotient/evidence/main.py',
)
QUOTIENT = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(QUOTIENT)
check = QUOTIENT.check


def positive_prefix(seed, a, length):
    x = seed
    Y0 = (a - 2) * seed + 1
    source = Fraction(0)
    product = Fraction(1)
    seen = set()
    s = 0
    for t in range(length):
        if x in seen:
            break
        seen.add(x)
        Y = (a - 2) * x + 1
        Z = Fraction(2**t * Y, a**s)
        check(
            Z == Y0 + source == Y0 * product,
            'positive normalization and full partial source agree',
        )
        check(Y0 * (t + 1) >= Z, 'distinct positive factors give the telescoping bound')
        check(2**t <= a**s * Y0 * (t + 1), 'exact elapsed-time inequality')
        if x % 2:
            check(
                source <= Y0 * t,
                'the entire preceding even run is charged at an odd ordinal',
            )
            x = (a * x + 1) // 2
            s += 1
        else:
            source += Fraction(2**t, a**s)
            product *= Fraction(Y + 1, Y)
            x //= 2


def main():
    args = evidence_parser(__doc__).parse_args()
    for a in (3, 5):
        for seed in (7, 27, 97, 871, 6171, 2**40 - 1):
            positive_prefix(seed, a, 100 if args.quick else 1000)
    word = QUOTIENT.curve(6000)
    for n in (12, 24, 32) if args.quick else (12, 16, 24, 32, 40, 48, 64, 96):
        answer = QUOTIENT.run_case(
            'curve_specialized',
            word,
            n,
            0,
            N=2 * n,
            full_degree=True,
            specialized=True,
            lam=Fraction(0),
        )
        check(
            answer.get('image_rank') == 2, 'declared curved full-Pade test has rank two'
        )
        check(
            answer['reconstructed_margin_positive'],
            'declared curved integral witness has positive priced margin',
        )
    for seed, a, eta in (
        (27, 3, 1),
        (7, 3, 1),
        (5, 3, -1),
        (17, 3, -1),
        (1, 5, 1),
        (7, 5, 1),
    ):
        answer = QUOTIENT.run_case(
            'integer_specialized_' + str(seed),
            QUOTIENT.word_integer(seed, 4000, a, eta),
            24,
            0,
            N=48,
            a=a,
            eta=eta,
            Y=(a - 2) * seed + eta,
            full_degree=True,
            specialized=True,
            lam=Fraction(0),
        )
        if not answer.get('character'):
            print(json.dumps(answer), flush=True)
        if seed == 27 and a == 3:
            first = answer['first_image']
            check(
                first[0] * 28 + first[1] == 0,
                'shortest finite control direction retains the exact bank root',
            )
            check(
                not answer['within_two_fifths'],
                'the finite all-prefix upper assertion fails exactly',
            )
        if seed == 7 and a == 5:
            first = answer['first_image']
            check(
                first[0] * 22 + first[1] == 0 and 22 % 3 == 1,
                'multiplier-five root and chart admissibility',
            )
    check(3**5 < 2**8, 'positive multiplier-three gap at normalized rate two fifths')
    check(
        5**5 > 2**8,
        'the same normalized rate supplies no multiplier-five contradiction',
    )
    return QUOTIENT.CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
