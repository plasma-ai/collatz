"""Standalone author recheck of the retained rational reset witnesses.

Inputs: assets/witnesses.json and assets/pole.json. Exact arithmetic and
finite certificates, a few seconds, no output files. Uses standard-library
integer/rational arithmetic and SymPy primality/factorization. Author
evidence only; the proof supplies unbounded concatenation and admission.
Run from the repository root:
uv run --no-sync python -O wiki/theory/g0_cycles/L12168_rational_reset_admission/evidence/main.py
"""

from fractions import Fraction as F
from math import gcd, lcm
from pathlib import Path
import json
from sympy import isprime, factorint

from tools import Checker, evidence_parser
from util.controls import check_controls

CHECKER = Checker(quiet=True)


def need(ok, msg):
    if not CHECKER.check(msg, bool(ok)):
        raise ValueError(msg)


def rho(w):
    # Direct sum, separate from the discovery driver's Horner recurrence.
    total = clock = 0
    for i, e in enumerate(w):
        total += 3 ** (len(w) - 1 - i) * 2**clock
        clock += e
    return total


def source_denominator(H, Y):
    # Put Z=184+251*k. This is a valid common denominator for all k.
    return lcm(((H * 184 + Y) / 251).denominator, H.denominator)


def main():
    evidence_parser(__doc__).parse_args()
    data = json.loads((Path(__file__).parent / 'assets/witnesses.json').read_text())
    Y0, Y1 = 27781, 29287
    four = data['four_words']
    for y, yp, w in ((Y0, Y1, four['low']), (Y1, Y0, four['high'])):
        need(len(w) == 25 and sum(w) == 40 and min(w) > 0, 'four word totals')
        need(251 * rho(w) == 2**40 * yp - 3**25 * y, 'four word identity')
    p0, p1 = data['unbounded_family']['prefixes']
    A, B = data['unbounded_family']['A'], data['unbounded_family']['B']
    need(
        len(p0) == len(p1) == 6 and sum(p0) == sum(p1) == 17, 'unbounded merger totals'
    )
    need(rho(p0) - rho(p1) == 6 * 3**6, 'unbounded merger difference')
    need(48 * A == 251 * 3**19 * (rho(p0) + 2**17) + 3**25 * Y0, 'coefficient of 3^r')
    need(48 * B == 251 * 2**36 + 2**40 * Y0, 'coefficient of 2^r')
    need(A > B > 0, 'positive unbounded family')
    for y in (Y0, Y1):
        need(
            (184 * A + 27 * y) % 251 == (184 * B + 27 * y) % 251 == 0,
            '251 admission at both anchors',
        )
    C0 = (A - B) // 251
    need(251 * C0 == A - B, 'source-conditioned denominator constant')
    # Calibrate the exact denominator identity, including q with a factor251.
    for r in list(range(1, 31)) + [125, 250]:
        q = 3**r - 2**r
        H = F(A * 3**r - B * 2**r, 27 * q)
        for k in (0, 1, 7):
            Z = 81 * ((184 * pow(81, -1, 251)) % 251 + 251 * k)
            target = (H * Z + Y0) / 251
            need(
                target.denominator == q // gcd(q, C0 * Z),
                'exact source-conditioned denominator',
            )
    need(
        [row['r'] for row in data['binary_witnesses']] == list(range(1, 31)),
        'thirty separate binary alphabets',
    )
    for row in data['binary_witnesses']:
        r = row['r']
        H = F(row['H'])
        n, b = 25 + r, 40 + r
        need(H > 0, 'positive coefficient')
        for y, w in ((Y0, row['low_word']), (Y1, row['high_word'])):
            need(len(w) == n and sum(w) == b and min(w) > 0, 'positive reset totals')
            need(
                251 * rho(w) == 1296 * (3**r - 2**r) * H + 2**b * Y0 - 3**n * y,
                'reset identity',
            )
        den = source_denominator(H, Y0)
        need(
            source_denominator(H, Y1) == den, 'same lattice denominator at both anchors'
        )
        for p in (2, 3):
            while den % p == 0:
                den //= p
        need(den == row['remaining_denominator'], 'retained denominator')
        product = 1
        for item in row['prime_orders']:
            p, e, o = item['p'], item['e'], item['order']
            need(isprime(p), 'factor is prime')
            product *= p**e
            c = pow(2, 40, p) * pow(pow(3, 25, p), -1, p) % p
            need(pow(c, o, p) == 1, 'order power')
            for prime in factorint(o):
                need(pow(c, o // int(prime), p) != 1, 'order minimality')
            if den % p == 0:
                need(o % 2 == 0, 'denominator prime cannot divide odd-J conductor')
        need(
            product == 3**r - 2**r and product % den == 0,
            'complete denominator support',
        )
    for multiplier, forcing, start in ((3, -1, 5), (3, -1, 17), (5, 1, 13), (5, 1, 17)):
        x = start
        seen = set()
        while x not in seen:
            seen.add(x)
            u = multiplier * x + forcing
            need(u > 0 and u % 2 == 0, 'native control transition')
            e = (u & -u).bit_length() - 1
            x = u // 2**e
        need(x == start, 'native control closes')
    need(
        (5 * F(1, 3) + 1) / 8 == F(1, 3),
        'power-three admission does not transfer to multiplier five',
    )
    check_controls(data, need, rho)
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
