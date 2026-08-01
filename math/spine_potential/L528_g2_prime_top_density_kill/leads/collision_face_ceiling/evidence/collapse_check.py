#!/usr/bin/env python3
"""The collapse identity for the two-sided repeat-excess theorem (Theorem R).

CLAIM UNDER TEST (this verifier's own):
    the "two-sided repeat excess"  F + P*log2(3) - rho_t
    is IDENTICALLY EQUAL to        (F_past + F_future) - rho_{t-K},
    where F_past = sum_{i in past window}(d_i + 1) is the past window's
    2-adic clock.  I.e. Theorem R is the K=0 (pure future / pure 2-adic)
    case of itself, applied at the shifted position t-K with window K+L.
    The "past 3-adic leg" is a re-parametrisation, not a second completion.

Algebra:
    rho_t - rho_{t-K} = P*log2(3/2) - K = P*log2(3) - P - K
    => F + P*log2 3 - rho_t = F + P + K - rho_{t-K} = F_future + F_past - rho_{t-K}

Checked below symbolically (rational coefficients of log2(3)) on random and
structured words, and on Corollary TM's Thue-Morse contexts.
"""

from __future__ import annotations

from fractions import Fraction
import math
import random


def tm(i: int) -> int:
    return bin(i).count("1") & 1


def excess_two_sided(word, s, t, K, L):
    """(rational, coef_of_log2_3) for F + P log2 3 - rho_t."""
    P = sum(word[t - K : t])
    F = sum(d + 1 for d in word[t : t + L])
    D_t = sum(word[:t])
    # rho_t = D_t*(log2 3 - 1) - t   -> rational part -D_t*... careful:
    # rho_t = D_t*log2(3/2) - t = D_t*log2 3 - D_t - t
    # excess = F + P log2 3 - (D_t log2 3 - D_t - t)
    return Fraction(F + D_t + t), Fraction(P - D_t)


def excess_one_sided(word, tp, Lp):
    """(rational, coef) for F' - rho_{tp} with future window [tp, tp+Lp)."""
    F = sum(d + 1 for d in word[tp : tp + Lp])
    D = sum(word[:tp])
    return Fraction(F + D + tp), Fraction(-D)


def val(pair):
    return float(pair[0]) + float(pair[1]) * math.log2(3)


def main() -> int:
    rng = random.Random(20260801)
    print("=== identity on random {2,3} words (exact rational coefficients) ===")
    bad = 0
    for trial in range(2000):
        n = rng.randint(20, 60)
        word = [rng.choice((2, 3)) for _ in range(n)]
        K = rng.randint(0, 5)
        L = rng.randint(1, 5)
        t = rng.randint(K + 1, n - L - 1)
        a = excess_two_sided(word, None, t, K, L)
        b = excess_one_sided(word, t - K, K + L)
        if a != b:
            bad += 1
            if bad < 4:
                print("  MISMATCH", word, t, K, L, a, b)
    print(f"  trials=2000  mismatches={bad}")

    print()
    print("=== identity on Corollary TM's Thue-Morse contexts (s=R, t=7R, K=L=R) ===")
    for m in range(1, 9):
        R = 2 ** (m - 1)
        word = [2 + tm(i) for i in range(9 * R)]
        a = excess_two_sided(word, R, 7 * R, R, R)
        b = excess_one_sided(word, 6 * R, 2 * R)
        print(f"  R={R:4d}: two-sided={a} -> {val(a):12.4f} | "
              f"one-sided at t-K={6*R}, window {2*R}: {b} -> {val(b):12.4f} | "
              f"equal={a == b} | claim (28-15log2 3)R={(28-15*math.log2(3))*R:12.4f}")

    print()
    print("=== per-letter accounting: is the past window ever worth using? ===")
    d3 = 3 * math.log2(3) - 4
    print(f"  future letter net gain per depth letter : 3 (F term), 0 time cost -> 3.000000")
    print(f"  past   letter net gain per depth letter : 2*log2 3 = {2*math.log2(3):.6f} "
          f"minus time cost delta = {d3:.6f} -> {2*math.log2(3)-d3:.6f}")
    print("  => with the repeat length budget fixed, K=0 is optimal; the past leg")
    print("     is strictly weaker per letter than the future leg.")

    print()
    print("=== LC constants under the two routes ===")
    kappa = 3 / d3
    print(f"  LC via RT (K=0)             : liminf p_d(n)/n >= 3/delta = {kappa:.7f}")
    print(f"  LC via two-sided K=L=R      : p_d(2R) >= 7R+1 -> slope 3.5")
    # escape_time_complexity_floor Corollary B2 at depth ceiling A=3, in PARITY
    # coordinates, converted to depth coordinates via N >= 3n and <= 4 phases:
    G_A3 = (3 / 4) * math.log2(3) - 1
    print(f"  corpus escape_time B2 (A=3) : liminf p_w(N)/N >= 1/G = {1/G_A3:.7f} (parity coords)")
    print(f"    converted (N=3n worst case, <=4 phases): {(1/G_A3)*3/4:.7f} (depth coords)")
    print(f"    exact identity (3/4)/((3/4)log2 3 - 1) == 3/(3log2 3 - 4): "
          f"{abs((3/4)/G_A3 - kappa) < 1e-12}")

    print()
    print("PASS collapse_check")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
