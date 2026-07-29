"""Structurally disjoint exact audit of L573.

The load-bearing modular reproduction uses a complete forward discrete-log
permutation, not the author's baby-step/giant-step solver.
"""

from __future__ import annotations

from array import array
from fractions import Fraction
from math import isqrt


K = 205_632_218_873_398_596_256
A = 325_919_355_854_421_968_365
P = 17_218_217
ORDER = P - 1
H_MIN, H_MAX = 2, 13_507
T_MIN, T_MAX = 2, 26
FLOOR_T = 11_235_001_691_093_021_257_301
N2 = 16_228_335_776_023_252_927_213
EXPECTED_FAMILY = 69_431_718_702_602_833_040_578_557
EXPECTED_EXCEPTIONAL = 4_032_457_178_060_887_624
EXPECTED_EXCLUDED = 69_431_714_670_145_654_979_690_933


def is_prime_trial(value: int) -> bool:
    if value < 2:
        return False
    if value % 2 == 0:
        return value == 2
    for divisor in range(3, isqrt(value) + 1, 2):
        if value % divisor == 0:
            return False
    return True


def count_residue(lo: int, hi: int, residue: int, modulus: int) -> int:
    return (hi - residue) // modulus - (lo - 1 - residue) // modulus


checks: list[tuple[str, bool, str]] = []


def check(name: str, condition: bool, detail: str) -> None:
    checks.append((name, condition, detail))
    print(f"{'PASS' if condition else 'FAIL'} {name}: {detail}")


check("conductor-prime", is_prime_trial(P), f"p={P}")
check(
    "conductor-divides-delta",
    pow(2, A, P) == pow(3, K, P) == 5_853_653,
    f"residue={pow(2, A, P)}",
)

z = 2 * pow(3, -1, P) % P
logs = array("i", [-1]) * P
value = 1
permutation_ok = True
for exponent in range(ORDER):
    if logs[value] != -1:
        permutation_ok = False
        break
    logs[value] = exponent
    value = value * z % P
check(
    "forward-log-permutation",
    permutation_ok and value == 1 and logs[0] == -1,
    f"visited={ORDER if permutation_ok else exponent}, closes_at={value}",
)

gk = pow(3, K, P)
pow2_k91 = pow(2, K + 91, P)
c_by_t = {
    t: (gk * (1 + pow(z, t, P)) - pow2_k91) % P
    for t in range(T_MIN, T_MAX + 1)
}

all_d_nonzero = True
all_classes = True
class_count = 0
minimum_first = ORDER
minimum_pair: tuple[int, int] | None = None
exceptional_total = 0

for h in range(H_MAX, H_MIN - 1, -1):  # reverse author's h direction
    ratio = 2 * pow(z, h, P) % P
    geom = 0
    power = 1
    for _ in range(90):
        geom = (geom + power) % P
        power = power * ratio % P
    d_h = 2 * gk * geom % P
    all_d_nonzero &= d_h != 0
    if d_h == 0:
        continue
    d_inv = pow(d_h, -1, P)
    hi = K - 89 * h - 2
    for t in range(T_MAX, T_MIN - 1, -1):  # reverse author's t direction
        target = -c_by_t[t] * d_inv % P
        exponent = logs[target]
        valid = exponent >= 0 and pow(z, exponent, P) == target
        all_classes &= valid
        if not valid:
            continue
        class_count += 1
        lo = max(16, t + 2)
        first = exponent if exponent >= lo else exponent + ORDER
        if first < minimum_first:
            minimum_first = first
            minimum_pair = (h, t)
        exceptional_total += count_residue(lo, hi, exponent, ORDER)

check(
    "all-affine-classes-forward-lookup",
    all_d_nonzero and all_classes and class_count == 337_650,
    f"classes={class_count}, all_D_nonzero={all_d_nonzero}",
)
check(
    "minimum-first-exception",
    minimum_first == 154 and minimum_pair == (5_846, 11),
    f"minimum={minimum_first}, pair={minimum_pair}",
)

# Closed arithmetic-series family count.  For t=2..14 the lower r bound is 16;
# for t=15..26 it is t+2.  This removes both nested summations.
h_count = H_MAX - H_MIN + 1
sum_h = (H_MIN + H_MAX) * h_count // 2
sum_lower_r = 13 * 16 + sum(range(17, 29))
family_total = (
    h_count * (25 * (K - 1) - sum_lower_r)
    - 25 * 89 * sum_h
)
excluded_total = family_total - exceptional_total
check(
    "closed-family-and-progression-counts",
    family_total == EXPECTED_FAMILY
    and exceptional_total == EXPECTED_EXCEPTIONAL
    and excluded_total == EXPECTED_EXCLUDED,
    f"family={family_total}, exceptional={exceptional_total}",
)

# Consequence-surface counterexample.  The pinned base certificate says
# b_2>N2+1/100.  At (h,t,r)=(2,2,16), the first positive rear term alone is
# >1, so x>N2+1.  Since b_t decreases with t, N2 is the largest base floor.
tail_lower = Fraction(2 * FLOOR_T * 2**16, 3**16)
check(
    "false-25-unit-interval-upgrade",
    tail_lower > 1,
    f"(h,t,r)=(2,2,16), first-tail lower bound={tail_lower} > 1; "
    f"base floor n2={N2}",
)

if not all(ok for _, ok, _ in checks):
    raise SystemExit(1)
print("L573 INDEPENDENT AUDIT: FORWARD-LOG COUNTS AND COUNTEREXAMPLE VERIFIED")
