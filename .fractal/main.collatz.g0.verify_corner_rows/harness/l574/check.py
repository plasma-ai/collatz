"""Independent exact audit of L574's liveness inventory and depth-1 constants."""

from __future__ import annotations

from fractions import Fraction
from math import comb


K = 205_632_218_873_398_596_256
FLOOR_T = 11_235_001_691_093_021_257_301
T_SHARP_UPPER = FLOOR_T + 1
T_COARSE_UPPER = 2**74
Q = Fraction(2, 3)
LIVE_EDGE = 2**58


checks: list[tuple[str, bool, str]] = []


def check(name: str, condition: bool, detail: str) -> None:
    checks.append((name, condition, detail))
    print(f"{'PASS' if condition else 'FAIL'} {name}: {detail}")


def upper_x_minus_f(t: int, tp: int, t_upper: int) -> Fraction:
    # Under Corollary G2, the positive tail is <dist(base,Z)<=1/2 and
    # the correction is subtracted.
    return t_upper * (Q**t + 2 * Q**tp) + Fraction(1, 2)


# Reverse the author's inventory order and apply a genuine non-liveness test.
declared = 0
ruled_out_sharp: list[tuple[int, int]] = []
ruled_out_coarse: list[tuple[int, int]] = []
for tp in range(400, 2, -1):
    for t in range(min(28, tp - 1), 1, -1):
        declared += 1
        if upper_x_minus_f(t, tp, T_SHARP_UPPER) <= LIVE_EDGE:
            ruled_out_sharp.append((t, tp))
        if upper_x_minus_f(t, tp, T_COARSE_UPPER) <= LIVE_EDGE:
            ruled_out_coarse.append((t, tp))

check("declared-pair-inventory", declared == 10_395, f"count={declared}")
check(
    "false-exact-live-count-sharp",
    len(ruled_out_sharp) == 741,
    f"provably non-live={len(ruled_out_sharp)}",
)
check(
    "false-exact-live-count-even-from-coarse-T",
    len(ruled_out_coarse) == 368,
    f"provably non-live using only T<2^74: {len(ruled_out_coarse)}",
)

pair = (28, 400)
sharp_upper = upper_x_minus_f(*pair, T_SHARP_UPPER)
coarse_upper = upper_x_minus_f(*pair, T_COARSE_UPPER)
check(
    "explicit-nonlive-pair",
    sharp_upper < LIVE_EDGE and coarse_upper < LIVE_EDGE,
    f"pair={pair}, floor(sharp upper)={sharp_upper.numerator // sharp_upper.denominator}, "
    f"floor(coarse upper)={coarse_upper.numerator // coarse_upper.denominator}",
)


def threshold_binary(i: int) -> int:
    def holds(p: int) -> bool:
        return (
            9000
            * 2 ** (i - 1)
            * 2**p
            * T_SHARP_UPPER
            < 3**p
        )

    lo, hi = 0, 512
    if not holds(hi):
        raise ArithmeticError("threshold bracket exhausted")
    while lo + 1 < hi:
        mid = (lo + hi) // 2
        if holds(mid):
            hi = mid
        else:
            lo = mid
    return hi


p2 = threshold_binary(2)
p91 = threshold_binary(91)
check("depth1-staircase-endpoints", (p2, p91) == (150, 302), f"{p2}, {p91}")

# The claimed depth-1 lower count, recomputed directly from the standard
# gap-removal bijection rather than by generating words.
coverage = 25 * comb(K - 489, 90)
check(
    "depth1-coverage-count",
    coverage > 10**1690 and len(str(coverage)) == 1692,
    f"digits={len(str(coverage))}",
)

if not all(ok for _, ok, _ in checks):
    raise SystemExit(1)
print("L574 INDEPENDENT AUDIT: SURVIVING DEPTH-1 CONSTANTS AND FALSE LIVE CENSUS VERIFIED")
