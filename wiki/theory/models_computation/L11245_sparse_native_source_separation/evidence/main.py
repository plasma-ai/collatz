"""Exact sparse minima and the twelve-term infinite-position enclosure.

Run from the repository root with uv run --no-sync python. Uses integers,
fractions and tools.Checker only. Exhausts the pruned exact search for at
most s terms, s=2..12, exponents 1..90 and coefficients +/-1, with leading
coefficient 1. The separately proved omitted-tail estimate reaches arbitrary
exponent positions. Expected runtime under ten seconds; no quick mode.
Does not establish an asymptotic bound in s or acquire native sparse rows.
"""

import json
from fractions import Fraction
from pathlib import Path

from tools import Checker, evidence_parser

U, P, Q = 90, 243, 128
DEN = P**U
WEIGHTS = [Q**u * P ** (U - u) for u in range(U + 1)]


def search(s):
    tails = [[0] * (U + 2) for _ in range(s)]
    for count in range(1, s):
        for u in range(U, 0, -1):
            tails[count][u] = WEIGHTS[u] + tails[count - 1][u + 1]
    best, witness, nodes = DEN, [], 0

    def visit(residual, first, remaining, chosen):
        nonlocal best, witness, nodes
        nodes += 1
        if nodes > 3_000_000:
            raise RuntimeError('sparse search budget exhausted without a certificate')
        if abs(residual) < best:
            best, witness = abs(residual), chosen
        if not remaining:
            return
        for u in range(first, U + 1):
            if abs(residual) - tails[remaining][u] >= best:
                break
            sign = -1 if residual > 0 else 1
            for coefficient in (sign, -sign):
                visit(
                    residual + coefficient * WEIGHTS[u],
                    u + 1,
                    remaining - 1,
                    chosen + [(u, coefficient)],
                )

    visit(DEN, 1, s - 1, [])
    return Fraction(best, DEN), witness


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    check = Checker()
    cases = json.loads(
        (Path(__file__).resolve().parent / 'assets/minima.json').read_text()
    )
    if [c['s'] for c in cases] != list(range(2, 13)):
        raise RuntimeError('complete stated support domain required')
    beta = Fraction(Q, P)
    tail = beta ** (U + 1) / (1 - beta)
    for case in cases:
        value, witness = search(case['s'])
        actual = abs(1 + sum(sign * beta**u for u, sign in witness))
        check.check(
            f'exact finite minimum and witness for at most {case["s"]} terms',
            actual == value == Fraction(case['minimum'])
            and list(map(list, witness)) == case['witness'],
        )
        check.check(
            f'infinite-position enclosure at support {case["s"]}',
            value - tail == Fraction(case['lower']),
        )
    lower = Fraction(cases[-1]['lower'])
    check.check('strict twelve-term lower bound', lower > Fraction(118, 10**12))
    check.check(
        'native source-zero exclusion threshold',
        212 * Fraction(118, 10**12) * Fraction(P, Q) ** 32 > 12,
    )
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
