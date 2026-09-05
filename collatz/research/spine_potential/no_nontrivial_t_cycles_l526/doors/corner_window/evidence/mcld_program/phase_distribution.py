#!/usr/bin/env python3
"""Section P: the first measurement of the phase route (ii) is about.

Sections C and TT of the page reduce the corner's completion side to one
question: where does the tail target

    t_x(r) = 2^(A - n_r) x - 3^(k_r) x_(n_r)  mod  L'_r(x)

sit inside [0, L'_r(x))?  Above the collapse threshold, survival requires
t_x(r) to land in [S_min, S_max] -- an interval of relative measure
2^-1.19e20 at the corner's crossing count.  Nothing else in this door
measures the phase at all.  This does, exactly -- both the tail target (the
obligation's own residue) and its full-word variant x*Delta mod L'_r(x)
(a per-x affine reparameterization, kept because it was the first quantity
measured and the two agreeing on uniformity is itself information).

Delta has ~3.3e20 bits and is never formed: every quantity is computed by
modular exponentiation, so every number handled here is a few hundred bits.
The 3-free conductor lcm needs no factorisation -- math.lcm and 3-removal
suffice -- so this measurement is independent of the exact battery's
Pollard-rho path.

Two independent start populations, a chi-square over 20 bins per phase, and
a planted control that must flip every uniformity verdict.
"""

from __future__ import annotations

import argparse
from fractions import Fraction
from math import lcm

A = 325919355854421968365
K = 205632218873398596256
T0 = 11235001691093021257301
XSTAR = 17233559145553948757361
R_VALUES = (1, 2, 4, 8)
BINS = 20

CHECKS: list[tuple[str, bool]] = []


def check(name: str, ok: bool, detail: str = "") -> None:
    CHECKS.append((name, bool(ok)))
    print(f"CHECK {name}: {'PASS' if ok else 'FAIL'} {detail}".rstrip())


def v2(n: int) -> int:
    return (n & -n).bit_length() - 1


def strip3(n: int) -> int:
    while n % 3 == 0:
        n //= 3
    return n


def starts_even_spacing(count: int) -> list[int]:
    width = XSTAR - T0
    out = []
    for i in range(count):
        x = T0 + (i + 1) * width // (count + 1)
        out.append(x + 1 if x % 2 == 0 else x)
    return out


def starts_stride(count: int) -> list[int]:
    """A second, structurally different population: a fixed odd stride from a
    point well inside the window."""
    base = T0 + (XSTAR - T0) // 3
    base += 1 if base % 2 == 0 else 0
    stride = 2 * 1_000_003
    return [base + i * stride for i in range(count)]


def phases(
    population: list[int], crossings: int, *, control: bool
) -> tuple[list[Fraction], list[Fraction]]:
    """Per start: (tail target t_x(r)/L', full-word variant (x*Delta mod L')/L')."""
    target_out, xdelta_out = [], []
    for x in population:
        current, modulus, letters, ones = x, 1, 0, 0
        for _ in range(crossings):
            s = v2(current + 1)
            u = (current + 1) >> s
            y = 3**s * u - 1
            d = v2(y)
            modulus = lcm(modulus, strip3(u))
            letters += s + d
            ones += s
            current = y >> d
        if modulus == 1:
            continue
        if control:
            # The control replaces both phases by x itself: astronomically
            # smaller than the modulus from r = 2 on (bottom bin), and forced
            # to the top bin at r = 1 (x = -1 mod every first conductor).
            residue = x % modulus
            target_out.append(Fraction(residue, modulus))
            xdelta_out.append(Fraction(residue, modulus))
            continue
        tail_target = (
            pow(2, A - letters, modulus) * x - pow(3, K - ones, modulus) * current
        ) % modulus
        delta = (pow(2, A, modulus) - pow(3, K, modulus)) % modulus
        target_out.append(Fraction(tail_target, modulus))
        xdelta_out.append(Fraction((x % modulus) * delta % modulus, modulus))
    return target_out, xdelta_out


def chi_square(values: list[Fraction]) -> tuple[float, list[int]]:
    counts = [0] * BINS
    for v in values:
        index = int(v * BINS)
        counts[min(index, BINS - 1)] += 1
    expected = len(values) / BINS
    return sum((c - expected) ** 2 / expected for c in counts), counts


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--count", type=int, default=2000)
    parser.add_argument("--control", action="store_true")
    args = parser.parse_args()

    # chi-square 5% critical value at 19 degrees of freedom is 30.14; 0.1% is
    # 43.82.  A uniform phase should sit comfortably below the first.
    for name, population in (
        ("even", starts_even_spacing(args.count)),
        ("stride", starts_stride(args.count)),
    ):
        for r in R_VALUES:
            target_vals, xdelta_vals = phases(population, r, control=args.control)
            for phase_name, values in (("target", target_vals), ("xdelta", xdelta_vals)):
                stat, counts = chi_square(values)
                mean = sum(values) / len(values)
                check(
                    f"phase_uniform_{phase_name}_{name}_r{r}",
                    stat < 43.82,
                    f"n={len(values)} chi2={stat:.2f} (crit 43.82 @ p=0.001) "
                    f"mean={float(mean):.6f} min_bin={min(counts)} max_bin={max(counts)}",
                )

    passed = sum(1 for _, ok in CHECKS if ok)
    total = len(CHECKS)
    print(f"RESULT: {'PASS' if passed == total else 'FAIL'} ({passed}/{total} checks)")
    return 0 if passed == total else 1


if __name__ == "__main__":
    raise SystemExit(main())
