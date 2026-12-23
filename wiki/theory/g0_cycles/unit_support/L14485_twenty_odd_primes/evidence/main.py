"""Check the extra descent octave and the prime bounds of L14485.

From the repository root run
uv run --no-sync python wiki/theory/g0_cycles/unit_support/L14485_twenty_odd_primes/evidence/main.py

Full mode checks [2^39,2^40) with a C++17 compiler on one core.
Allow a few minutes. Quick mode checks [2^21,2^22) in seconds.
Both modes use unsigned 64-bit arithmetic with exact Python fallback
and check the rational comparisons. The proof supplies the induction
and uses the earlier finite checks in L13889 without rerunning them.
"""

from __future__ import annotations

import subprocess
from fractions import Fraction
from math import gcd, isqrt, prod
from pathlib import Path
from tempfile import TemporaryDirectory

from tools import Checker, evidence_parser


def drops(x: int) -> bool:
    y = x
    for _ in range(4096):
        y = (3 * y + 1) // 2 if y % 2 else y // 2
        if y < x:
            return True
    return False


def descent(checker: Checker, h: int) -> None:
    source = Path(__file__).parent / 'util' / 'descent.cpp'
    with TemporaryDirectory() as folder:
        exe = Path(folder) / 'descent'
        subprocess.run(
            ['c++', '-std=c++17', '-O3', str(source), '-o', str(exe)], check=True
        )
        result = subprocess.run(
            [str(exe), str(h)], text=True, capture_output=True, check=True
        )
    lines = result.stdout.splitlines()
    covered, tested, skipped, count = map(int, lines[-1].split())
    print(
        f'Height {h}, rows cover {covered}, direct {tested}, inverse {skipped}, fallback {count}'
    )
    checker.check(
        'coverage',
        covered + tested + skipped == 1 << h and min(covered, tested, skipped) > 0,
    )
    checker.check('fallback count', count == len(lines) - 1)
    checker.check('fallback descent', all(drops(int(x)) for x in lines[:-1]))


def logs(u: int) -> tuple[Fraction, Fraction]:
    terms = sum(Fraction(2, (2 * i + 1) * u ** (2 * i + 1)) for i in range(30))
    return terms, terms + Fraction(2, 61 * u**59 * (u**2 - 1))


def main() -> int:
    args = evidence_parser(
        'Check the additional descent octave and power bounds.'
    ).parse_args()
    checker = Checker()
    p, q = 16785921, 10590737
    a, b = 301994, 190537
    checker.check('neighbor determinant', a * q - p * b == 1)
    l, h = logs(3)
    r, s = logs(5)
    checker.check('lower endpoint', (p - q) * h < q * r)
    checker.check('upper endpoint', b * (s + Fraction(1, 3 << 40)) < (a - b) * l)
    checker.check('prime count', 22 * 2**18 < b + q == 10781274)
    primes = [p for p in range(5, 234) if all(p % i for i in range(2, isqrt(p) + 1))]
    counts = {
        j: sum(p % (2 * j) in (1, 2 * j - 1) for p in primes if p <= 127)
        for j in range(5, 65)
        if gcd(j, 6) == 1
    }
    expected = dict.fromkeys([43, 47, 59, 61], 0)
    expected.update(dict.fromkeys([23, 25, 29, 31, 35, 37, 41, 49, 53, 55], 1))
    expected.update({5: 12, 7: 9, 11: 5, 13: 3, 17: 3, 19: 2})
    checker.check('candidate prime counts', counts == expected)
    fraction = 3 + sum(1 - Fraction(s + 1, 2**s) for j, s in counts.items() if j > 7)
    checker.check('twenty primes', 2**21 * fraction == 10616832 < b + q)
    radical = 131 * prod(primes[:19])
    checker.check(
        'odd radical', radical == 889264693083603693955232229095 < prod(primes[:21])
    )
    group = [p for p in primes if p % 24 in (1, 11, 17, 19)]
    checker.check('restricted support', len(group) == 22 and group[-1] == 233)
    descent(checker, 21 if args.quick else 39)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
