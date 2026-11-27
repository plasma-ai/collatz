"""Exact finite identities and negative controls; no asymptotic proof audit."""

from __future__ import annotations

from fractions import Fraction as Q
from itertools import product

from tools import Checker, evidence_parser

CHECKER = Checker(quiet=True)


def require(condition, label):
    if not CHECKER.check(label, bool(condition)):
        raise ValueError(label)


def step(n):
    return n // 2 if n % 2 == 0 else (3 * n + 1) // 2


def numerator_word(p, v, s, k):
    return int('1' + p + v * k + s, 2)


def period_bits(c):
    rem = c.numerator % c.denominator
    den = c.denominator
    seen = {}
    bits = []
    while rem not in seen:
        seen[rem] = len(bits)
        digit, rem = divmod(2 * rem, den)
        bits.append(digit)
    return bits[seen[rem] :]


def inverse_checks():
    count = 0
    max_diff_bits = 0
    examples = []
    for p, v, s in [
        ('', '0', ''),
        ('', '1', ''),
        ('01', '10', '0'),
        ('10', '001', '11'),
        ('11', '0110', '101'),
        ('0', '00001', '01'),
    ]:
        l = len(v)
        n0, n1 = (numerator_word(p, v, s, k) for k in (0, 1))
        a = Q(n1 - n0, 2**l - 1)
        b = n0 - a
        c_rec = n1 - 2**l * n0
        require(a > 0 and c_rec.denominator == 1, 'a > 0 and c_rec.denominator == 1')
        for t in (2, 3, 4):
            mod = 3 ** (t + 1)
            residues = []
            r = n0 % mod
            while r not in residues:
                residues.append(r)
                r = (2**l * r + c_rec) % mod
            require(r == residues[0], 'r == residues[0]')
            candidates = [i for i, r in enumerate(residues) if r % 3]
            if not candidates:
                continue
            k0 = candidates[0]
            j = next(
                j
                for j in range(2 * 3**t)
                if (pow(2, j, mod) * residues[k0] + 1) % mod == 0
            )
            c = 2 ** (t + j) * a / 3**t
            d = 2**t * (2**j * b + 1) / 3**t - 1
            bits = period_bits(c)
            if set(bits) != {0, 1}:
                continue
            reserve = (
                (abs(d.numerator) // d.denominator + 3).bit_length() + len(bits) + 3
            )
            for h in (3, 4, 5):
                k = k0 + h * len(residues)
                target = 2**j * numerator_word(p, v, s, k)
                source = 2**t * (target + 1) // 3**t - 1
                require(
                    (target + 1) % mod == 0 and source % 3 == 2,
                    '(target + 1) % mod == 0 and source % 3 == 2',
                )
                x = source
                for _ in range(t):
                    require(
                        x > 1 and x % 2 == 1 and x % 3, 'x > 1 and x % 2 == 1 and x % 3'
                    )
                    x = step(x)
                require(x == target, 'x == target')
                scaled = c * 2 ** (l * k)
                truncated = scaled.numerator // scaled.denominator
                require(source == scaled + d, 'source == scaled + d')
                require(
                    source >> reserve == truncated >> reserve,
                    'source >> reserve == truncated >> reserve',
                )
                max_diff_bits = max(max_diff_bits, (source ^ truncated).bit_length())
                count += 1
            examples.append(
                {
                    'p': p,
                    'v': v,
                    's': s,
                    't': t,
                    'j': j,
                    'k_period': len(residues),
                    'real_period': len(bits),
                    'suffix_reserve': reserve,
                }
            )
    return {
        'segments_checked': count,
        'largest_changed_suffix_bits': max_diff_bits,
        'families': examples,
    }


def frequency_checks():
    from collections import Counter
    from math import gcd

    for d in (1, 7, 31):
        for t in range(2, 7):
            q = d * 3**t
            for a in (1, 2, 5):
                if gcd(a, q) != 1:
                    continue
                bits = period_bits(Q(a, q))
                counts = Counter(
                    tuple(bits[(i + j) % len(bits)] for j in range(3))
                    for i in range(len(bits))
                )
                require(
                    sum(counts.values()) == len(bits),
                    'all cyclic three-block starts counted',
                )
                error = max(
                    abs(Q(counts.get(w, 0), len(bits)) - Q(1, 8))
                    for w in product((0, 1), repeat=3)
                )
                # Direct fixed-spacing envelope, deliberately not a limit assertion.
                require(
                    error <= Q(4, 3 ** (t - 1)),
                    'finite normal-period discrepancy envelope',
                )


def run():
    inverse_checks()
    frequency_checks()


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    try:
        run()
    except (
        ValueError,
        TypeError,
        KeyError,
        IndexError,
        ArithmeticError,
        OSError,
    ) as error:
        CHECKER.check('well-formed exact inputs', False, str(error))
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
