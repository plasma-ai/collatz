#!/usr/bin/env python3
"""Cross-check of the third exact point
against the derivation's brick, and of the child's Lemma A gloss.

Everything exact.  For the two big rungs the all-rotation constant c_max is
not computable in reasonable time (h rotations x q terms), so the L363 /
child-Lemma-A' UPPER bound c_max < q*3^q is substituted: a ceiling that fires
with the upper bound fires with the true constant, so the substitution is
conservative in the direction that matters.
"""

from __future__ import annotations

RUNGS = {           # (h, q, h', q')
    "(84,53)": (84, 53, 485, 306),
    "(1054,665)": (1054, 665, 24727, 15601),
    "(50508,31867)": (50508, 31867, 125743, 79335),
    "(176251,111202)": (176251, 111202, 301994, 190537),
}

EXPECTED = {
    "(50508,31867)": {"shifted": 125758, "prefix": 37633},
    "(176251,111202)": {"shifted": 302010, "prefix": 62888},
}


def largest_shifted(N: int, D: int, c: int) -> int:
    """max b with D*2^b + c < 2^N (exact)."""
    num = (1 << N) - c - 1          # D*2^b <= 2^N - c - 1
    return (num // D).bit_length() - 1


def largest_prefix(N: int, D: int, c: int) -> int:
    """max b with (D*2^b + c)^2 < 2^N (exact, by integer sqrt bracket)."""
    import math
    R = math.isqrt((1 << N) - 1)    # (D2^b+c)^2 < 2^N  <=>  D2^b+c <= R
    return ((R - c) // D).bit_length() - 1


def advertised(M: int, D: int) -> int:
    """The lead's / child's b*: written floor(M - log2 D), computed BOTH ways
    so the D = power-of-two discrepancy is visible."""
    strict = 0                      # max b with D*2^b < 2^M   (child's words)
    while D * (1 << (strict + 1)) < (1 << M):
        strict += 1
    nonstrict = 0                   # max b with D*2^b <= 2^M  (= floor(M-log2 D))
    while D * (1 << (nonstrict + 1)) <= (1 << M):
        nonstrict += 1
    return strict, nonstrict


print(f"{'rung':>16} {'N':>8} {'bits D':>8} {'shift(cmax_ub)':>15} "
      f"{'shift adv strict/nonstrict':>28} {'prefix(cmax_ub)':>16} {'prefix adv':>11}")
for name, (h, q, hp, qp) in RUNGS.items():
    D = 3 ** q - (1 << h)
    N = h + hp - 2
    c_ub = q * 3 ** q               # L363 / Lemma A' upper bound on c_max
    sh = largest_shifted(N, D, c_ub)
    pr = largest_prefix(N, D, c_ub)
    assert D * (1 << sh) + c_ub < (1 << N)
    assert D * (1 << (sh + 1)) + c_ub >= (1 << N)
    assert (D * (1 << pr) + c_ub) ** 2 < (1 << N)
    assert (D * (1 << (pr + 1)) + c_ub) ** 2 >= (1 << N)
    if name in EXPECTED:
        assert sh == EXPECTED[name]["shifted"], (name, "shifted", sh)
        assert pr == EXPECTED[name]["prefix"], (name, "prefix", pr)
    a_s, a_n = advertised(N, D)
    pa_s = 0
    while (D * (1 << (pa_s + 1))) ** 2 <= (1 << N):
        pa_s += 1
    print(f"{name:>16} {N:>8} {D.bit_length():>8} {sh:>15} "
          f"{str(a_s) + ' / ' + str(a_n):>28} {pr:>16} {pa_s:>11}")

print()
print("child's claimed third exact point: prefix 37633 / shifted 125758 at (50508,31867)")
h, q, hp, qp = RUNGS["(50508,31867)"]
D = 3 ** q - (1 << h)
N = h + hp - 2
c_ub = q * 3 ** q
sh, pr = largest_shifted(N, D, c_ub), largest_prefix(N, D, c_ub)
print(f"  recomputed kernel-safe (c <= q*3^q): shifted {sh}, prefix {pr}")
print(f"  match: shifted {sh == 125758}, prefix {pr == 37633}")
assert sh == EXPECTED["(50508,31867)"]["shifted"]
assert pr == EXPECTED["(50508,31867)"]["prefix"]

print()
print("(3,2) — the derivation brick vs the child's Lemma A gloss:")
h, q, hp, qp = 3, 2, 8, 5
D = 3 ** q - (1 << h)
N = h + hp - 2
for cname, c in (("c_plus=7", 7), ("c_max=10", 10)):
    print(f"  D={D} N={N} {cname}: exact largest firing b = {largest_shifted(N, D, c)}")
a_s, a_n = advertised(N, D)
print(f"  child's b* by its own definition (max b: D 2^b < 2^N) = {a_s}")
print(f"  the gloss 'that is floor(N - log2 D)'                  = {a_n}")
print(f"  -> gloss overstates by {a_n - a_s} exactly when D is a power of two")
