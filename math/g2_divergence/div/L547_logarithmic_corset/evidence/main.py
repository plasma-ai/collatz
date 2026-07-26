#!/usr/bin/env python3
"""Fresh finite checks for the L547 logarithmic-corset claim.

Everything in a verdict path is exact integer/``Fraction`` arithmetic through
the shared ``tools`` evidence harness.  Where the statement mentions 2^{-3L/2}
(irrational for odd L), the check is performed on the squared rational
inequality, which is equivalent for positive quantities.

* the delta' closed forms by parity and the envelope
  delta'(L) <= (4L + 41/20) 2^{-3L/2}, exactly, L = 2..600, with a
  falsifiability probe;
* certified convergence of the logarithmic corset at c = 1 (cap 21) and
  c = 7/10: exact partial sums plus an analytic tail built from the
  closed-form step-contraction ratio and the exact Q-tail closed form;
* the sharpness scan at c = 2/3 and c = 1/2 (the all-j argument is
  _proof.md section 4);
* the sharpened closing cap by exact dyadic p-series comparison at sample
  epsilons 1 and 2, and its j/log2 j gain identity;
* the exact log-corset partition on four complete reference orbits, with the
  L343(a) run cap checked on every run;
* the improvement factor against the in-tree linear-weighted criterion.

Expected runtime: a few seconds, single mode.  Exit 0 means these finite
arithmetic checks passed; it is not an independent verification of the
theorem.
"""

from __future__ import annotations

import sys
import time
from fractions import Fraction

from tools import Checker, evidence_parser


# ------------------------------------------------------------ primitives ----
def e_min(L: int) -> int:
    """E_min(L) = (L-1) + floor((L-1)/2) (L329(b))."""
    m = L - 1
    return m + m // 2


def l_star(j: int) -> int:
    """L*(j) = min{L : E_min(L) >= j+1} = ceil(2(j+1)/3) + 1."""
    return -((-2 * (j + 1)) // 3) + 1


def tail_closed(L: int) -> Fraction:
    """tail(L) = sum_{K>L} 2^{-E_min(K)}, closed form per L335(e)."""
    if L % 2 == 0:
        return Fraction(12, 7) / (8 ** (L // 2))
    return Fraction(5, 7) / (8 ** ((L - 1) // 2))


def delta_prime(L: int) -> Fraction:
    return Fraction(L, 1 << e_min(L)) + tail_closed(L)


def delta_prime_closed(L: int) -> Fraction:
    """delta'(L) = (4L + 12/7) 8^{-L/2} (even) / (L + 5/7) 8^{-(L-1)/2} (odd).

    Both exponents are integers on their parity class, so both forms are
    exactly rational; they are what the step-contraction ratio below reads.
    """
    if L % 2 == 0:
        return (4 * L + Fraction(12, 7)) / (8 ** (L // 2))
    return (L + Fraction(5, 7)) / (8 ** ((L - 1) // 2))


def q_j(j: int, lower: int) -> int:
    """Q_j(L_0) = L_0^2 + sum_{L=L_0+1}^{L*(j)-1} L."""
    return lower * lower + sum(range(lower + 1, l_star(j)))


def ceil_log2(j: int) -> int:
    """ceil(log2 j) for j >= 1, by bit length -- no floating point."""
    return (j - 1).bit_length()


def corset(c: Fraction, j: int) -> int:
    """L_0^{(c)}(j) = max(2, ceil(c * log2 j)).

    ceil(c*log2 j) is evaluated exactly: it is the least n with 2^(n/c) >= j,
    i.e. the least n with 2^(n * c.denominator) >= j^(c.numerator).
    """
    n = 0
    while 2 ** (n * c.denominator) < j**c.numerator:
        n += 1
    return max(2, n)


# ------------------------------------------------------- 1. delta' bound ----
def check_delta_envelope(checker: Checker) -> None:
    """Closed forms, then delta'(L) <= (4L + 41/20) 2^{-3L/2} (squared form)."""
    checker.check(
        "delta' closed forms by parity, L = 2..600",
        all(delta_prime(L) == delta_prime_closed(L) for L in range(2, 601)),
    )
    worst_L, worst_slack = 0, Fraction(10**9)
    ok = True
    for L in range(2, 601):
        lhs = delta_prime(L) ** 2
        rhs = (4 * L + Fraction(41, 20)) ** 2 / Fraction(8**L)
        ok = ok and lhs <= rhs
        slack = rhs / lhs
        if slack < worst_slack:
            worst_L, worst_slack = L, slack
    checker.check("delta'(L) <= (4L + 41/20) 2^{-3L/2}, L = 2..600", ok)
    print(
        f"    envelope tightest at L={worst_L}, slack factor {float(worst_slack):.4f}"
    )
    # The envelope is what makes the corset work; confirm it is not vacuous by
    # checking it also fails for a deliberately too-small coefficient.
    checker.check(
        "envelope is tight enough to be falsifiable (L/2 coefficient fails)",
        any(
            delta_prime(L) ** 2 > (Fraction(1, 2) * L) ** 2 / Fraction(8**L)
            for L in range(2, 40)
        ),
    )


# --------------------------------------------- 2/3/4. the corset threshold ---
def corset_majorant_term(c: Fraction, j: int) -> Fraction:
    """The block-j majorant delta'(L_0(j)) + Q_j(L_0(j)) 2^{-j}, or 0 if empty."""
    lower = corset(c, j)
    if lower >= l_star(j):
        return Fraction(0)
    return delta_prime(lower) + Fraction(q_j(j, lower), 1 << j)


def corset_partial(c: Fraction, upper_j: int) -> Fraction:
    return sum((corset_majorant_term(c, j) for j in range(2, upper_j + 1)), Fraction(0))


def check_convergence(checker: Checker, c: Fraction, j_cut: int, cap: Fraction) -> None:
    """Exact partial sum through j_cut plus a certified analytic tail.

    delta'-part: group the tail by the VALUE n of the corset.  L_0(j) = n means
    2^((n-1)/c) < j <= 2^(n/c), so at most 2^ceil(n/c) indices j take the value
    n and the group contributes at most t(n) := 2^ceil(n/c) delta'(n).  With
    step = 2 c.numerator, ceil((n+step)/c) = ceil(n/c) + 2 c.denominator
    exactly (the step is a whole period of the ceiling), and by the closed
    forms checked in leg 1 the step ratio is exactly

        t(n+step)/t(n) = 2^(2 den - 3 num) (1 + step/(n + q)),

    q = 3/7 for even n, 5/7 for odd n -- strictly decreasing in n across both
    parities, so rho evaluated at n_geo dominates every later step ratio.  The
    geometric factor 2^(2 den - 3 num) < 1 is exactly c > 2/3: the threshold
    is where the certificate's contraction comes from.

    Q-part: Q_j(L_0) <= (3/2)(j+3)^2 on every nonempty band, and the tail is
    the exact closed form sum_{j>J} (3/2)(j+3)^2 2^{-j}
    = (3/2) 2^{-(J+1)} (2(J+4)^2 + 4(J+4) + 6).
    """
    partial = corset_partial(c, j_cut)
    num, den = c.numerator, c.denominator
    step = 2 * num
    geo_factor = Fraction(2) ** (2 * den - 3 * num)

    def t(n: int) -> Fraction:
        return Fraction(1 << -((-n * den) // num)) * delta_prime(n)

    def step_ratio(n: int) -> Fraction:
        q = Fraction(3, 7) if n % 2 == 0 else Fraction(5, 7)
        return geo_factor * (1 + Fraction(step) / (n + q))

    n0 = corset(c, j_cut + 1)
    ident_ok = all(t(n + step) / t(n) == step_ratio(n) for n in range(n0, n0 + 50))

    n_geo = n0
    while step_ratio(n_geo) >= 1 or step_ratio(n_geo + 1) >= 1:
        n_geo += 1
        if n_geo > n0 + 400:
            checker.check(
                f"corset c={c} converges: partial(j<={j_cut}) + certified tail"
                f" < {float(cap)}",
                False,
                "no contraction within 400 levels",
            )
            return
    rho = max(step_ratio(n_geo), step_ratio(n_geo + 1))
    exact_head = sum((t(n) for n in range(n0, n_geo)), Fraction(0))
    geo_head = sum((t(n) for n in range(n_geo, n_geo + step)), Fraction(0))
    tail_delta = exact_head + geo_head / (1 - rho)
    top = j_cut + 4
    tail_q = Fraction(3, 2) * (2 * top * top + 4 * top + 6) / (1 << (j_cut + 1))
    total = partial + tail_delta + tail_q
    checker.check(
        f"corset c={c} converges: partial(j<={j_cut}) + certified tail < {float(cap)}",
        ident_ok and geo_factor < 1 and total < cap,
    )
    tail_q_display = (
        "<1e-300" if tail_q < Fraction(1, 10**300) else f"<={float(tail_q):.3e}"
    )
    print(
        f"    c={c}: partial={float(partial):.9f} n_geo={n_geo} "
        f"rho={float(rho):.6f} tail_delta<={float(tail_delta):.4f} "
        f"tail_Q{tail_q_display} total<={float(total):.6f}"
    )


def check_sharpness(checker: Checker, c: Fraction, j_hi: int) -> None:
    """At c <= 2/3 the majorant diverges, by comparison with sum (log2 j)/j.

    The all-j argument is _proof.md section 4, by cases on whether the
    corset's floor L_0 = 2 binds: when c log2 j <= 1, trivially
    delta'(2) = 17/14 > 1/j >= c (log2 j)/j; otherwise L_0 - 1 <= c log2 j
    and E_min(L) <= 3(L-1)/2 give delta'(L_0) > L_0/j >= c (log2 j)/j.
    Since sum_j (log2 j)/j diverges, so does the majorant.  The scan below
    corroborates the block inequality on the rational minorant
    c (ceil(log2 j) - 1)/j <= c (log2 j)/j.
    """
    bad = [
        j
        for j in range(9, j_hi)
        if corset(c, j) < l_star(j)
        and corset_majorant_term(c, j) < c * Fraction(ceil_log2(j) - 1, j)
    ]
    checker.check(
        f"corset c={c} DIVERGES: term(j) >= c (log2 j)/j (harmonic-log comparison)",
        not bad,
        "" if not bad else f"violations at {bad[:5]}",
    )


# ------------------------------------------------- 5. sharpened closing cap ---
def check_closing_cap(checker: Checker) -> None:
    """(log2 j) R_j 2^{-j} summable when R_j = O(2^j/(j (log2 j)^{2+eps}))."""
    # At the cap shape the weighted term is 1/(j (log2 j)^(1+eps)); on the
    # dyadic group 2^k <= j < 2^(k+1) there are 2^k terms, each at most
    # 2^-k k^-(1+eps) since log2 j >= k there, so the comparison series is
    # bounded by sum_k k^-(1+eps).  Certify exact partial sums plus the
    # integral tail 1/((p-1) K^(p-1)) at the sample epsilons 1 and 2.
    K = 200
    for eps in (1, 2):
        p = 1 + eps
        partial = sum((Fraction(1, k**p) for k in range(1, K + 1)), Fraction(0))
        tail = Fraction(1, (p - 1) * K ** (p - 1))
        checker.check(
            f"closing cap R_j=O(2^j/(j (log2 j)^(2+{eps}))) -> summable "
            f"(dyadic comparison sum_k k^-(1+{eps}))",
            partial + tail < 2,
        )
        print(f"    eps={eps}: certified comparison upper {float(partial + tail):.12f}")
    # The admissible entry-count threshold rises by exactly j/log2 j: at eps=1
    # the new shape is 2^j/(j L^3) against the superseded 2^j/(j^2 L^2), L=log2 j.
    ratios = {j: Fraction(j, ceil_log2(j)) for j in (1 << 8, 1 << 12, 1 << 16, 1 << 20)}
    checker.check(
        "sharpened cap admits a factor j/log2 j MORE entries than the "
        "superseded 2^j/(j^2 (log2 j)^(1+eps)) shape",
        all(
            Fraction(1 << j, j * ceil_log2(j) ** 3)
            == Fraction(j, ceil_log2(j)) * Fraction(1 << j, j * j * ceil_log2(j) ** 2)
            for j in (1 << 8, 1 << 12, 1 << 16)
        ),
    )
    print(
        "    gain factor j/log2 j = " + ", ".join(f"{j}:{r}" for j, r in ratios.items())
    )


# -------------------------------------------------- 6. reference-orbit pivot --
def syracuse_next(x: int) -> int:
    y = 3 * x + 1
    while y % 2 == 0:
        y //= 2
    return y


def odd_orbit(seed: int) -> list[int]:
    pts, x = [], seed
    while x != 1:
        pts.append(x)
        x = syracuse_next(x)
    pts.append(1)
    return pts


def orbit_runs(points: list[int]) -> dict[int, list[int]]:
    runs: dict[int, list[int]] = {}
    current_j, dwell = None, 0
    for x in points:
        j = x.bit_length() - 1
        if j == current_j:
            dwell += 1
            continue
        if current_j is not None and current_j >= 2:
            runs.setdefault(current_j, []).append(dwell)
        current_j, dwell = j, 1
    if current_j is not None and current_j >= 2:
        runs.setdefault(current_j, []).append(dwell)
    return runs


def check_reference_orbits(checker: Checker) -> None:
    c = Fraction(1)
    for seed in (27, 26623, 82411, (1 << 20) - 1):
        runs = orbit_runs(odd_orbit(seed))
        mass = sum(
            (Fraction(d, 1 << j) for j, ds in runs.items() for d in ds), Fraction(0)
        )
        short = sum(
            (
                Fraction(d, 1 << j)
                for j, ds in runs.items()
                for d in ds
                if d < corset(c, j)
            ),
            Fraction(0),
        )
        mid = sum(
            (
                Fraction(d, 1 << j)
                for j, ds in runs.items()
                for d in ds
                if corset(c, j) <= d < l_star(j)
            ),
            Fraction(0),
        )
        hov = sum(
            (
                Fraction(d, 1 << j)
                for j, ds in runs.items()
                for d in ds
                if d >= l_star(j)
            ),
            Fraction(0),
        )
        checker.check(
            f"orbit {seed}: log-corset partition is exact and mid <= C_log(1)",
            short + mid + hov == mass and mid < 18,
        )
        # L343(a): every run's dwell is capped -- the hover channel is closed.
        checker.check(
            f"orbit {seed}: L343(a) cap dwell <= 2L*(j)-1 holds on every run",
            all(d <= 2 * l_star(j) - 1 for j, ds in runs.items() for d in ds),
        )
        print(
            f"    orbit {seed}: mass={float(mass):.6f} short={float(short):.6f} "
            f"mid={float(mid):.6f} hov={float(hov):.6f}"
        )


# ----------------------------------------- 7. improvement over in-tree L343 ---
def check_improvement(checker: Checker) -> None:
    """L343(c) needs sum j R_j 2^-j; the corset needs only sum (log2 j) R_j 2^-j."""
    ratios = [Fraction(j, max(1, ceil_log2(j))) for j in (16, 64, 256, 4096, 65536)]
    checker.check(
        "criterion weight improves by the factor j / log2 j",
        all(r > 1 for r in ratios) and ratios[-1] > 4000,
    )
    print(
        "    j/log2(j) at j=16,64,256,4096,65536 = " + ", ".join(str(r) for r in ratios)
    )
    # Sanity: the in-tree L343(c) weight dominates the new one everywhere.
    checker.check(
        "new weight (log2 j) <= old weight (2L*(j)-1) for every j >= 2",
        all(ceil_log2(j) <= 2 * l_star(j) - 1 for j in range(2, 5000)),
    )


# ----------------------------------------------------------------- driver ----
def main() -> None:
    evidence_parser(
        "Verify L547: the exact delta' envelope, certified log-corset "
        "convergence above c = 2/3 and majorant divergence at and below it, "
        "the sharpened closing cap, and the corset partition on reference "
        "orbits.",
        quick=False,
    ).parse_args()
    checker = Checker()

    started = time.monotonic()
    print("L547 logarithmic corset -- exact checks")
    check_delta_envelope(checker)
    check_convergence(checker, Fraction(1), 1 << 12, Fraction(21))
    check_convergence(checker, Fraction(7, 10), 1 << 12, Fraction(10**6))
    check_sharpness(checker, Fraction(2, 3), 1 << 13)
    check_sharpness(checker, Fraction(1, 2), 1 << 13)
    print(
        f"C_log(1) exact partial through j=2^14: "
        f"{float(corset_partial(Fraction(1), 1 << 14)):.9f}"
    )
    check_closing_cap(checker)
    check_reference_orbits(checker)
    check_improvement(checker)
    elapsed = time.monotonic() - started
    print(f"L547 finite checks completed in {elapsed:.3f}s")
    sys.exit(checker.finish())


if __name__ == "__main__":
    main()
