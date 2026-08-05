#!/usr/bin/env python3
"""Exact checks for D2, including the finite-threshold correction.

Takes --output (default beside this file).  The planted --control sign changes
the +S prefix identity to -S and must exit 1.
"""

from __future__ import annotations

import argparse
import json
from fractions import Fraction
from math import lcm
from pathlib import Path


def carry(bits: list[int]) -> int:
    qs = [i for i, bit in enumerate(bits) if bit]
    k = len(qs)
    return sum(3 ** (k - 1 - i) * 2**q for i, q in enumerate(qs))


def cylinder_start(bits: list[int]) -> int:
    """Least positive member of the parity cylinder for bits."""
    n, f, s = len(bits), sum(bits), carry(bits)
    modulus = 2**n
    c = (-s * pow(3, -f, modulus)) % modulus
    return c if c else modulus


def run(x: int, bits: list[int]) -> int:
    y = x
    for bit in bits:
        if y % 2 != bit:
            raise AssertionError((x, bits, y, bit))
        y = (3 * y + 1) // 2 if bit else y // 2
    return y


def strip_three(n: int) -> int:
    while n % 3 == 0:
        n //= 3
    return n


def lprime_for_blocks(x: int, blocks: list[tuple[int, int]]) -> int:
    bits = [bit for s, d in blocks for bit in ([1] * s + [0] * d)]
    y = x
    starts: list[int] = []
    positions = []
    p = 0
    for s, d in blocks:
        positions.append((p, s))
        p += s + d
    trajectory = []
    for bit in bits:
        trajectory.append(y)
        assert y % 2 == bit
        y = (3 * y + 1) // 2 if bit else y // 2
    L = 1
    for p, s in positions:
        z = trajectory[p]
        assert (z + 1) % 2**s == 0
        u = (z + 1) // 2**s
        assert u % 2 == 1
        L = lcm(L, strip_three(u))
        starts.append(z)
    return L


parser = argparse.ArgumentParser()
parser.add_argument(
    "--output",
    type=Path,
    default=Path(__file__).with_name("excursion_bridge_results.json"),
)
parser.add_argument("--control", choices=["sign"], default=None)
args = parser.parse_args()

checks: list[dict[str, object]] = []
failures: list[str] = []


def check(name: str, condition: bool, detail: object = "") -> None:
    checks.append({"name": name, "pass": bool(condition), "detail": str(detail)})
    if not condition:
        failures.append(name)
    print(f"[{'PASS' if condition else 'FAIL'}] {name}: {detail}")


R = Fraction(1250, 267)
check("support limit converts exactly to 1250/267",
      Fraction(5, 2) / Fraction(267, 500) == R, R)

analogue_prefixes = {
    "one_six_run": [1] * 6 + [0],
    "fourteen_heavy_blocks": [1, 1, 0] * 14,
    "E_macro": ([1] * 4 + [0]) * 4 + ([1] * 3 + [0]) * 2,
}
analogue_rows = []
for name, bits in analogue_prefixes.items():
    # Pin the following bit to odd, so x_n is a crossing boundary.
    x0 = cylinder_start(bits + [1])
    xn = run(x0, bits)
    n, f, s = len(bits), sum(bits), carry(bits)
    rhs = 3**f * x0 + (-s if args.control == "sign" else s)
    check(name + " affine prefix identity", 2**n * xn == rhs,
          f"x0={x0}, xn={xn}, n={n}, f={f}, S={s}")
    check(name + " has positive +1 carry", s > 0, s)
    breach = 267 * 3**f >= 1250 * 2**n
    check(name + " crosses the discrepancy threshold", breach)
    check(name + " forces a strict 1250/267 excursion",
          267 * xn > 1250 * x0,
          f"{267*xn} > {1250*x0}")
    analogue_rows.append({"name": name, "x0": x0, "xn": xn,
                          "n": n, "f": f, "carry": s})

# Exact non-converse.
x0 = 55
bits = [int(c) for c in "11100111101011011101"]
xn = run(x0, bits)
f, n, s = sum(bits), len(bits), carry(bits)
check("non-converse row endpoint", (n, f, xn, s) == (20, 14, 263, 12712193))
check("non-converse row has rho below R", 267 * 3**f < 1250 * 2**n)
check("non-converse row nevertheless exceeds R", 267 * xn > 1250 * x0)
check("non-converse affine correction is exact", 2**n * xn == 3**f * x0 + s)

# The exact finite threshold and literal counterexample to the uncorrected
# composition.
f, k, n, a_tail = 5, 3, 6, 7
R_fk = (
    Fraction(5, 2) - 2 * Fraction(2, 3) ** k
) / (Fraction(267, 500) + Fraction(2, 3) ** f)
rho = Fraction(3**f, 2**n)
check("finite threshold value", R_fk == Fraction(231750, 80881), R_fk)
check("finite threshold is strictly below the limit", R_fk < R)
check("counterexample rho lies in the missing interval", R_fk < rho < R, rho)

prefix = [1] * 5 + [0]
x0 = 159
xn = run(x0, prefix)
check("counterexample prefix endpoint", xn == 607, xn)
check("counterexample has no R excursion", 267 * xn <= 1250 * x0)
P = carry(prefix)
tail_positions = (0, 2, 5)
tail_bits = [int(i in tail_positions) for i in range(a_tail)]
V = carry(tail_bits)
whole = prefix + tail_bits
K, A = sum(whole), len(whole)
S = carry(whole)
check("counterexample positive cell", (K, A, 2**A - 3**K) == (8, 13, 1631))
check("counterexample split identity", S == 3**k * P + 2**n * V,
      f"S={S}, P={P}, V={V}")
check("counterexample full carry band", 500 * S < 767 * 3**K,
      f"{500*S} < {767*3**K}")
L_counter = lprime_for_blocks(x0, [(5, 1)])
D_counter = S - x0 * (2**A - 3**K)
check("counterexample has nontrivial first-crossing Lprime", L_counter == 5,
      L_counter)
check("counterexample passes literal MCLD divisibility",
      D_counter % L_counter == 0, f"D={D_counter}, Lprime={L_counter}")
deviation = V - (3**k - 2**k)
height_cap = 2**a_tail - 2 ** (k - 1)
support_cap = Fraction(3 ** (k + 1) - 2 ** (k + 1), 2)
check("counterexample height branch holds", deviation < height_cap,
      f"{deviation} < {height_cap}")
check("counterexample support branch fails", deviation >= support_cap,
      f"{deviation} >= {support_cap}")

# Stretch: same finite block word, different survivor verdicts.
blocks = [(1, 1), (1, 1)]
word = [1, 0, 1, 0]
K_s, A_s, S_s = sum(word), len(word), carry(word)
Delta_s = 2**A_s - 3**K_s
check("survivor-variation cell", (K_s, A_s, S_s, Delta_s) == (2, 4, 7, 7))
survivor_rows = []
for x, expected_L, expected in [(17, 7, True), (33, 221, False)]:
    check(f"x={x} lies in the fixed parity cylinder", run(x, word) > 0)
    L = lprime_for_blocks(x, blocks)
    D = S_s - x * Delta_s
    verdict = D % L == 0
    check(f"x={x} exact 3-free lcm", L == expected_L, L)
    check(f"x={x} survivor verdict", verdict == expected, f"D={D}, L={L}")
    survivor_rows.append({"x": x, "Lprime": L, "D": D, "survives": verdict})

# Exact corner constants named by the plan.  No universal orbit cap is asserted.
K0 = 205632218873398596256
A0 = 325919355854421968365
r2 = (2 * A0 - K0 + 7) // 8
check("corner r2 exact", r2 == 55775811604430667560, r2)
check("corner cap is rational without decimal rounding", R == Fraction(1250, 267))

# The band-derived rho floor and the prefix carry floor bridge R-R_fk
# uniformly once f,k >= 134.  The failure at 133 records the least threshold
# obtained by this particular uniform estimate.
XSTAR = 17233559145553948757361


def uniform_margin(B: int) -> tuple[Fraction, Fraction]:
    qB = Fraction(2, 3) ** B
    lower = Fraction(500, 767) * (1 - qB) ** 2 / XSTAR
    threshold = (
        Fraction(5, 2) - 2 * qB
    ) / (Fraction(267, 500) + qB)
    return lower, R - threshold


lower133, gap133 = uniform_margin(133)
lower134, gap134 = uniform_margin(134)
check("uniform carry margin does not yet close at 133", lower133 <= gap133)
check("uniform carry margin closes exactly at 134", lower134 > gap134,
      "exact Fraction comparison")
check("collapse prefixes automatically have f>=134", r2 > 134)

# For 3 <= k <= 133, combine rho<R with theta<1001/1000 and the exact
# residual identity 2^a/3^k=theta*rho.  A coarse exact bound on (2/3)^f
# then reduces the finite-threshold correction to two residual cells.
theta_hi = Fraction(1001, 1000)
epsilon = Fraction(1, 2**1000)
check("corner f is large enough for the epsilon bound", K0 - 133 > 3000)
check("(2/3)^3000 is below 2^-1000 by a small atom", 2 * 8 < 27)
unresolved_cells = []
resolved_margins = []
for residual_k in range(3, 134):
    qk = Fraction(2, 3) ** residual_k
    lower_threshold = (
        Fraction(5, 2) - 2 * qk
    ) / (Fraction(267, 500) + epsilon)
    residual_a = 0
    while Fraction(2 ** (residual_a + 1), 3**residual_k) < theta_hi * R:
        residual_a += 1
    z = Fraction(2**residual_a, 3**residual_k)
    if z < lower_threshold:
        resolved_margins.append((lower_threshold - z, residual_k, residual_a))
    else:
        unresolved_cells.append([residual_k, residual_a])
check("residual drift enumeration leaves exactly two cells",
      unresolved_cells == [[5, 10], [15, 26]], unresolved_cells)
check("residual drift enumeration closes 129 of 131 k-values",
      len(resolved_margins) == 129, len(resolved_margins))

result = {
    "verdict": "PASS" if not failures else "FAIL",
    "control": args.control,
    "R": [R.numerator, R.denominator],
    "finite_counterexample_threshold": [R_fk.numerator, R_fk.denominator],
    "corner_margin_repair": {
        "Xstar": XSTAR,
        "least_certified_B": 134,
        "B133_closes": lower133 > gap133,
        "B134_closes": lower134 > gap134,
        "terminal_unresolved_cells": unresolved_cells,
        "terminal_resolved_k_count": len(resolved_margins),
    },
    "analogue_rows": analogue_rows,
    "survivor_variation": survivor_rows,
    "checks": checks,
    "failures": failures,
}
args.output.parent.mkdir(parents=True, exist_ok=True)
args.output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
print(f"RESULT: {result['verdict']} ({len(checks)-len(failures)}/{len(checks)} checks)")
raise SystemExit(0 if not failures else 1)
