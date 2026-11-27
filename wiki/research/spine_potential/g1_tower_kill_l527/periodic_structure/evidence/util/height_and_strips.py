"""Exact tests for integer coding in a bank interval and prefix-strip bounds."""

from fractions import Fraction
from math import gcd
from random import Random


from checks import check


def sd(w, q):
    a = s = 0
    for k in w:
        s = q * s + (1 << a)
        a += k
    return s, (1 << a) - q ** len(w)


cycles = (
    (3, 1, (2,), (1,)),
    (3, -1, (1,), (1,)),
    (3, -1, (1, 2), (5, 7)),
    (3, -1, (1, 1, 1, 2, 1, 1, 4), (17, 25, 37, 55, 41, 61, 91)),
    (9, -1, (3,), (1,)),
    (5, 1, (1, 4), (1, 3)),
    (5, 1, (1, 1, 5), (13, 33, 83)),
    (5, 1, (1, 3, 3), (17, 43, 27)),
)

coding_tests = 0
for q, sign, w, banks in cycles:
    check(len(set(banks)) == len(banks), "Nonprimitive control")
    for i, m in enumerate(banks):
        check(q * m + sign == (1 << w[i]) * banks[(i + 1) % len(w)], "Bad control")
    low, high = min(banks), max(banks)
    h, alphabet = min(w), len(set(w))
    r = 0
    while (1 << (h * r)) < high:
        r += 1
    check(len(banks) <= alphabet ** r, "Integer prefix-count bound")
    seen = {}
    for i, m in enumerate(banks):
        prefix = tuple(w[(i + j) % len(w)] for j in range(r))
        sp, _, = sd(prefix, q)
        modulus = 1 << sum(prefix)
        check((q ** r * m + sign * sp) % modulus == 0, "Prefix residue")
        check(prefix not in seen, "Two banks occupy one sufficiently long prefix cylinder")
        seen[prefix] = m
        coding_tests += 1

# Verify the elementary numerical anchor for the all-depth argument.
check(3 ** 2048 > 720 * 1440 ** 15 * 2048 ** 224, "Depth anchor")
check(3 ** 2048 > 2 ** 3072, "Power-of-two lower bound")
check(720 * 1440 ** 15 * 2048 ** 224 < 2 ** 2639, "Power-of-two upper bound")
check(Fraction(2048, 2048 - 224) < 3, "Monotonicity ratio bound")

rng = Random(10811)
strip_tests = 0
for _ in range(1200):
    q = rng.choice((3, 5, 9, 27, 81))
    t = rng.randrange(2, 35)
    q_t = q ** t
    n = q_t.bit_length()  # Q^t < 2^n < 2 Q^t, exactly.
    k = n // t
    b = rng.randrange(max(1, k))
    a = [(n * i + t - 1) // t for i in range(t + 1)]
    e = [0] + [rng.randrange(b + 1) for _ in range(t - 1)] + [0]
    z = tuple(a[i + 1] + e[i + 1] - a[i] - e[i] for i in range(t))
    check(min(z) >= k - b >= 1, "Lost the valuation floor")
    sw, delta = sd(z, q)
    bank = Fraction(sw, delta)
    values = []
    for v in z:
        values.append(bank)
        bank = (q * bank + 1) / (1 << v)
    check(bank == values[0], "Rational closure")
    ratio = max(values) / min(values)
    check(ratio < 1 << (b + 2), "Nearest-clock prefix-strip range")

    # Avoid logarithms: t*D_i is integral, and raising the range comparison
    # to t turns |log_2 R - span(D)| <= epsilon into an exact rational check.
    discrepancies = [t * (a[i] + e[i]) - n * i for i in range(t)]
    span_scaled = max(discrepancies) - min(discrepancies)
    two_eps_t = Fraction(1 << (n * t), q ** (t * t))
    ratio_t = ratio ** t
    two_span_t = 1 << span_scaled
    check(Fraction(two_span_t, 1) / two_eps_t <= ratio_t <= two_span_t * two_eps_t,
          "Bank-range/discrepancy relation")
    strip_tests += 1

print({"integer_coding_cases": coding_tests, "prefix_strip_cases": strip_tests,
       "depth_anchor": 2048, "all_exact_checks_passed": True}, flush=True)
