"""Certified lower bounds on any uniform constant C with N_{a+b} <= C*N_a*N_b.

Tier 0 (author-recorded). Sign-neutral class bookkeeping: this file counts
parity classes and asserts NO cycle-exclusion statement of any kind.

Companion to `main.py` and `bridge_horns.py` in this directory. Those two
close the exact (C = 1) multiplicative laws in both directions. This file
prices the one variant that would still deliver a finite-to-asymptotic
bridge: a UNIFORM constant C with N_{a+b} <= C*N_a*N_b for all a, b (Fekete
applied to log(C*N_n) would make finite ratios upper-bound the rate up to C).

Any valid C must satisfy C >= N_{2a}/(N_a)^2 for every a, so with the
directed grid's certified enclosures L_h <= N_h <= U_h (same construction
`main.py` certifies: ceil-rounded budget grid undercounts true survivors,
floor-rounded grid overcounts, height and odd-count exact in both),

    C >= L_{2a} / (U_a)^2

is a certified rational lower bound. This file asserts that the certified
diagonal cells CLIMB strictly across a = 10..60 and pass 6.5 at a+b = 20 and
190.9 at a+b = 120.

STANDING: computational evidence against the uniform-constant variant, not a
proof. The proved brackets mu^h/poly <= N_h <= (h+1)*mu^h are too loose to
decide it (at a = b they yield a vacuous bound). Deciding it needs two-sided
control of the subexponential prefactor. The power-law fit printed at the end
is MEASURED and carries no evidentiary weight.

Usage:
    python uniform_c.py                    # full -> exit 0
    python uniform_c.py --planted-control  # must exit nonzero
"""

from __future__ import annotations

import argparse
import sys
from decimal import Decimal, getcontext
from fractions import Fraction

getcontext().prec = 40

# ---------------------------------------------------------------- L619 constants
T0 = 11235001691093021257301
C_ = 5998557454460927500061           # (D+1)

FAILURES: list[str] = []


def check(label: str, condition: bool, detail: str = "") -> None:
    suffix = f": {detail}" if detail else ""
    if condition:
        print(f"[PASS] {label}{suffix}", flush=True)
    else:
        print(f"[FAIL] {label}{suffix}", flush=True)
        FAILURES.append(label)


# ------------------------------------------------------------------ directed grid
def grid(R: int, max_h: int, direction: str, want: tuple[int, ...]) -> dict[int, int]:
    """Directed budget grid at resolution R: state (f, q) with height and odd
    count exact; an even step at time k adds ceil/floor of
    R*T0*2^k / (C_*3^f) grid units; retain while q <= R."""
    layer = {(2, 0): 1}
    out = {2: 1}
    pow3 = [3 ** i for i in range(max_h + 2)]
    for k in range(2, max_h):
        nxt: dict[tuple[int, int], int] = {}
        lim = 1 << (k + 1)
        for (f, q), cnt in layer.items():
            f2 = f + 1                       # odd letter
            if lim <= pow3[f2]:
                nxt[(f2, q)] = nxt.get((f2, q), 0) + cnt
            if lim <= pow3[f]:               # even letter
                num = R * T0 * (1 << k)
                den = C_ * pow3[f]
                inc = -(-num // den) if direction == "ceil" else num // den
                q2 = q + inc
                if q2 <= R:
                    nxt[(f, q2)] = nxt.get((f, q2), 0) + cnt
        layer = nxt
        out[k + 1] = sum(layer.values())
    return {h: out[h] for h in want}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--planted-control", action="store_true",
                    help="mutate the h=120 threshold; the run must FAIL")
    args = ap.parse_args()

    print("Uniform-constant variant: certified diagonal lower bounds on C")
    print(f"python={sys.version.split()[0]}")

    R = 16384
    halves = (10, 15, 20, 25, 30, 35, 40, 45, 50, 55, 60)
    want = tuple(sorted(set(halves) | {2 * a for a in halves}))
    L = grid(R, 121, "ceil", want)
    U = grid(R, 121, "floor", want)

    check("grid coherence: L_h <= U_h at every used depth",
          all(L[h] <= U[h] for h in want))

    print(f"   a   a+b=2a    C >= L_2a/(U_a)^2   (R = {R})")
    cells: list[Fraction] = []
    for a in halves:
        lb = Fraction(L[2 * a], U[a] ** 2)
        cells.append(lb)
        print(f"  {a:>3}   {2*a:>5}     {float(lb):>14.3f}")
    check("certified cells climb strictly across a = 10..60",
          all(cells[i] < cells[i + 1] for i in range(len(cells) - 1)))
    check("C >= 6.5 already at a+b = 20 (exact: 2*L_20 > 13*U_10^2)",
          2 * L[20] > 13 * U[10] ** 2,
          f"C >= {float(cells[0]):.3f}")
    # planted control mutates the numerator threshold 1909 -> 1910 (C > 191.0);
    # the true cell is 190.912..., pinned strictly between, so the mutated
    # assertion must fail
    thresh = 1910 if args.planted_control else 1909
    label = ("PLANTED mutated h=120 threshold (C > 191.0)"
             if args.planted_control else
             "C > 190.9 at a+b = 120 (exact: 10*L_120 > 1909*U_60^2)")
    check(label, 10 * L[120] > thresh * U[60] ** 2,
          f"C >= {float(cells[-1]):.3f}")

    # MEASURED diagnostic only: power-law fit of the diagonal cells
    a1, a2 = halves[2], halves[-1]
    c1 = Fraction(L[2 * a1], U[a1] ** 2)
    c2 = Fraction(L[2 * a2], U[a2] ** 2)
    d = (Decimal(c2.numerator * c1.denominator)
         / Decimal(c2.denominator * c1.numerator)).ln() \
        / (Decimal(a2) / Decimal(a1)).ln()
    print(f"[MEASURED] power-law exponent of the diagonal, a={a1}..{a2}: "
          f"d = {d:.4f} (no evidentiary weight)")

    if FAILURES:
        print(f"[FAIL] {len(FAILURES)} check(s) failed: {FAILURES}")
        sys.exit(1)
    print("[PASS] all requested checks completed")


if __name__ == "__main__":
    main()
