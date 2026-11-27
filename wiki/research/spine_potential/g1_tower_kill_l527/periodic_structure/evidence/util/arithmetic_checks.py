"""Exact continued-fraction, inverse-product and counting counterexample checks."""

from __future__ import annotations

import json
from fractions import Fraction
from math import comb
from pathlib import Path

from checks import check


def cf(a: int, b: int) -> list[int]:
    """Return the standard finite continued fraction of a positive rational."""
    out = []
    while b:
        q, r = divmod(a, b)
        out.append(q)
        a, b = (b, r)
    return out


def cv(seq: list[int]) -> list[tuple[int, int]]:
    """Return every convergent numerator and denominator."""
    p0, p1, q0, q1 = (0, 1, 1, 0)
    out = []
    for a in seq:
        p0, p1, q0, q1 = (p1, a * p1 + p0, q1, a * q1 + q0)
        out.append((p1, q1))
    return out


def selected_cf(Y: int, H: int, s: int) -> tuple[list[int], int, int, int]:
    """Choose the expansion with the specified penultimate determinant sign."""
    seq = cf(Y, H)
    for alt in (seq, [*seq[:-1], seq[-1] - 1, 1]):
        cc = cv(alt)
        p, z = cc[-2]
        if Y * z - H * p == s:
            qpp = cc[-3][1] if len(cc) >= 3 else 0
            check(alt[-1] * z + qpp == H, 'H == alt[-1] * z + qpp')
            return (alt, p, z, qpp)
    raise ArithmeticError((Y, H, s))


def v2(x: int) -> int:
    """Return the exact binary valuation of a nonzero integer."""
    check(x, 'x')
    return (x & -x).bit_length() - 1


def closure(Q: int, sign: int, word: tuple[int, ...]) -> tuple[int, int, int]:
    """Check every edge of a retained cycle and return its closure data."""
    a = S = 0
    for k in word:
        S = Q * S + (1 << a)
        a += k
    delta = (1 << a) - Q ** len(word)
    check(
        sign * delta > 0 and S % abs(delta) == 0,
        'sign * delta > 0 and S % abs(delta) == 0',
    )
    m = sign * S // delta
    source = m
    for k in word:
        value = Q * m + sign
        check(value > 0 and v2(value) == k, 'value > 0 and v2(value) == k')
        m = value >> k
    check(m == source, 'm == source')
    return (S, abs(delta), source)


out = {}
for Y, H, sign, C in [(27, 32, 1, Fraction(18, 5)), (3, 4, 1, Fraction(3, 2))]:
    seq, p, z, qpp = selected_cf(Y, H, sign)
    exact = Fraction(z, H) < 1 / C
    check(exact == (Fraction(H, z) > C), 'exact == (Fraction(H, z) > C)')
    out.setdefault('cf_threshold_examples', []).append(
        {
            'Y': Y,
            'H': H,
            's': sign,
            'C': str(C),
            'cf': seq,
            'p': p,
            'z': z,
            'qpp': qpp,
            'claimed_a_plus_one': seq[-1] + 1 > C,
            'actual_smallness': exact,
        }
    )
cf_count = 0
threshold_false = []
for q in (3, 5):
    for d in range(1, 7):
        for u in range(1, 25):
            Y = q ** (d * u)
            for E in range(1, 49):
                H = 1 << E
                for s in (1, -1):
                    seq, p, z, qpp = selected_cf(Y, H, s)
                    check(z == s * pow(Y, -1, H) % H, 'z == s * pow(Y, -1, H) % H')
                    check(seq[-1] * z + qpp == H, 'H == seq[-1] * z + qpp')
                    check(
                        (Y * z - s) % (2 * H) == H * (p % 2),
                        '(Y * z - s) % (2 * H) == H * (p % 2)',
                    )
                    cf_count += 1
                    for h in (1, 2):
                        C2 = q ** (2 * d) * (1 << (2 * h - 1) * (u - 1))
                        actual = z * z * C2 < H * H
                        necessary = (seq[-1] + 1) ** 2 > C2
                        if necessary and (not actual) and (len(threshold_false) < 5):
                            threshold_false.append(
                                {
                                    'q': q,
                                    'd': d,
                                    'u': u,
                                    'h': h,
                                    'E': E,
                                    's': s,
                                    'cf': seq,
                                    'z': z,
                                    'qpp': qpp,
                                    'C2': C2,
                                }
                            )
out['cf_identity_cases'] = cf_count
out['threshold_counterexamples_at_L10773_form'] = threshold_false
valuation_example = None
composition_example = None
for u1 in range(1, 17):
    for u2 in range(1, 17):
        for E1 in range(2, 9):
            for E2 in range(E1 + 1, 10):
                Y1, Y2, H1, H2 = (3**u1, 3**u2, 1 << E1, 1 << E2)
                z1, z2 = (pow(Y1, -1, H1), pow(Y2, -1, H2))
                w1, w2 = ((Y1 * z1 - 1) // H1, (Y2 * z2 - 1) // H2)
                defect = Y1 * Y2 * (z1 * z2) - 1
                if valuation_example is None and v2(defect) != E1 + v2(w1):
                    valuation_example = {
                        'u1': u1,
                        'u2': u2,
                        'E1': E1,
                        'E2': E2,
                        'z1': z1,
                        'z2': z2,
                        'w1': w1,
                        'w2': w2,
                        'actual': v2(defect),
                        'claimed': E1 + v2(w1),
                    }
                if composition_example is None and defect % (H1 * H2) == 0:
                    composition_example = {
                        'u1': u1,
                        'u2': u2,
                        'E1': E1,
                        'E2': E2,
                        'z1': z1,
                        'z2': z2,
                        'w1': w1,
                        'w2': w2,
                        'z12': pow(Y1 * Y2, -1, H1 * H2),
                    }
out['composition_valuation_counterexample'] = valuation_example
out['composition_product_can_work'] = composition_example
Y1, Y2, H = (3, 3**13, 8)
z1, z2 = (pow(Y1, -1, H), pow(Y2, -1, H))
w1, w2 = ((Y1 * z1 - 1) // H, (Y2 * z2 - 1) // H)
check(w1 % 2 == w2 % 2 == 1, 'w1 % 2 == w2 % 2 == 1')
check(z1 * z2 == pow(Y1 * Y2, -1, H * H), 'z1 * z2 == pow(Y1 * Y2, -1, H * H)')
out['composition_odd_quotients_counterexample'] = {
    'Y1': Y1,
    'Y2': Y2,
    'H': H,
    'z1': z1,
    'z2': z2,
    'w1': w1,
    'w2': w2,
    'z12': z1 * z2,
}
repeated_cases = 0
for s in (1, -1):
    for Y in (3, 9, 27, 81, 5, 25):
        for E in range(2, 20):
            H = 1 << E
            z = s * pow(Y, -1, H) % H
            w = (Y * z - s) // H
            if w % 2 == 0:
                continue
            for r in range(2, 50):
                defect = Y**r * s ** (r + 1) * z**r - s
                check(
                    v2(defect) == E + v2(r) < r * E, 'v2(defect) == E + v2(r) < r * E'
                )
                repeated_cases += 1
out['repeated_exact_inverse_product_cases'] = repeated_cases
for Q, sign, base, repeats in [
    (3, -1, (1,), 6),
    (3, 1, (2,), 8192),
    (5, 1, (1, 4), 64),
    (181, 1, (3, 12), 3),
    (9, -1, (3,), 20),
]:
    word = base * repeats
    S, delta, bank = closure(Q, sign, word)
    W = comb(sum(word) - 1, len(word) - 1)
    check(delta > 256 * W, '256 * W < delta')
    out.setdefault('small_count_ratio_integer_controls', []).append(
        {
            'Q': Q,
            's': sign,
            'base': list(base),
            'repeats': repeats,
            't': len(word),
            'N': sum(word),
            'bank': bank,
            'ratio_less_than_1_over_256': True,
            'W': W if W.bit_length() < 1000 else None,
            'delta': delta if delta.bit_length() < 1000 else None,
        }
    )
target = Path(__file__).resolve().parents[1] / 'output' / 'arithmetic_checks.json'
check(cf_count == 27648, 'Complete continued-fraction identity domain')
check(repeated_cases == 5184, 'Complete exact-quotient repetition domain')
check(
    bool(threshold_false), 'The weaker endpoint threshold has an exact counterexample'
)
check(
    valuation_example is not None and composition_example is not None,
    'Both inverse-product counterexamples retained',
)
target.write_text(json.dumps(out, indent=2) + '\n')
print(json.dumps(out, indent=2))
