#!/usr/bin/env python3
"""Exact checks for D1, the block-law dichotomy.

The mathematical proof is in block_law_dichotomy.md.  This driver:
  * pins the s,d convention to the filed MCLD/L118/L620 bytes;
  * re-derives the two affine macros with Fraction arithmetic;
  * checks the exact limiting carry-band margin;
  * checks three explicit upper-approximation analogue cells;
  * checks the compressed actual-corner block schedule.

It takes its JSON destination through --output, defaulting beside itself.
The planted --control cap changes 767/500 to 766/500 and must exit 1.
"""

from __future__ import annotations

import argparse
import hashlib
import json
from fractions import Fraction
from pathlib import Path


def find_repo(start: Path) -> Path:
    for p in (start, *start.parents):
        if (p / "collatz" / "lemmas.md").is_file():
            return p
    raise RuntimeError("could not locate repository root")


def affine_block(s: int, d: int) -> tuple[Fraction, Fraction]:
    den = 2 ** (s + d)
    return Fraction(3**s, den), Fraction(3**s - 2**s, den)


def compose(blocks: list[tuple[int, int]]) -> tuple[Fraction, Fraction]:
    """Return a,c for the chronological composition x |-> a*x+c."""
    a, c = Fraction(1), Fraction(0)
    for s, d in blocks:
        aa, cc = affine_block(s, d)
        a, c = aa * a, aa * c + cc
    return a, c


def carry_from_bits(bits: list[int]) -> int:
    """Carry recurrence: 2^n x_n = 3^f x_0 + S."""
    s = 0
    for n, bit in enumerate(bits):
        if bit:
            s = 3 * s + 2**n
    return s


parser = argparse.ArgumentParser()
parser.add_argument(
    "--output",
    type=Path,
    default=Path(__file__).with_name("block_law_results.json"),
)
parser.add_argument("--control", choices=["cap"], default=None)
args = parser.parse_args()

failures: list[str] = []
checks: list[dict[str, object]] = []


def check(name: str, condition: bool, detail: object = "") -> None:
    checks.append({"name": name, "pass": bool(condition), "detail": str(detail)})
    if not condition:
        failures.append(name)
    print(f"[{'PASS' if condition else 'FAIL'}] {name}: {detail}")


# ---------------------------------------------------------------------------
# Convention pin.
repo = find_repo(Path(__file__).resolve())
sources = {
    "mcld": repo
    / "collatz/research/spine_potential/no_nontrivial_t_cycles_l526/doors/corner_window/mcld_program.md",
    "l620": repo / "collatz/theory/g0_cycles/L620_corner_crossing_survival_density/_index.md",
    "l118": repo / "collatz/theory/g0_cycles/L118_joint_local_blindness/_index.md",
}
source_text = {key: path.read_text() for key, path in sources.items()}
digests = {
    key: hashlib.sha256(path.read_bytes()).hexdigest() for key, path in sources.items()
}
check(
    "MCLD pins the conductor run coordinate s",
    "x_ν + 1 = 2^{s_ν} u_ν" in source_text["mcld"],
)
check(
    "MCLD pins positive s,d crossing spends",
    "Every crossing block\nspends `s_ν ≥ 1` ones and `d_ν ≥ 1` excess halvings"
    in source_text["mcld"],
)
check(
    "MCLD pins the whole-word block tie",
    "d̄/s̄ = H/K = A/K − 1" in source_text["mcld"],
)
check(
    "L118 pins circuit words as 1^k 0^e blocks",
    "parity word 1^{k_1} 0^{e_1} ... 1^{k_m}" in source_text["l118"]
    and "0^{e_m}" in source_text["l118"],
)
check(
    "L620's h/delta law is probabilistic, not a word prohibition",
    "the jumps delta_i and the\n  inter-crossing runs h_i are independent"
    in source_text["l620"],
)

# ---------------------------------------------------------------------------
# Macro arithmetic.
E = [(4, 1)] * 4 + [(3, 1)] * 2
R = [(1, 2)]
a, c = compose(E)
b, c_r = compose(R)
u = c / (a - 1)
v = c_r / (1 - b)
check("E totals are (f,d,n,r)=(22,6,28,6)",
      (sum(s for s, _ in E), sum(d for _, d in E),
       sum(s + d for s, d in E), len(E)) == (22, 6, 28, 6))
check("E multiplier", a == Fraction(3**22, 2**28), a)
check("E affine constant", c == Fraction(41470607017, 268435456), c)
check("E negative fixed point magnitude", u == Fraction(41470607017, 31112624153), u)
check("R multiplier", b == Fraction(3, 8), b)
check("R positive fixed point", v == Fraction(1, 5), v)
check("E is expanding", a > 1, a)
check("R is contracting", 0 < b < 1, b)

cap = Fraction(766 if args.control == "cap" else 767, 500)
limit = u + v
margin = cap - limit
check("full-band limiting margin is positive", margin > 0, margin)
if args.control is None:
    check(
        "recorded exact 767/500 margin",
        margin == Fraction(16816801551, 15556312076500),
        margin,
    )
check("named prefix rate is inside bite range",
      Fraction(17095, 10000) < Fraction(11, 3) <= Fraction(36868, 10000),
      Fraction(11, 3))
check("one E macro breaches the lower edge",
      1250 * 2**28 < 267 * 3**22,
      f"{1250 * 2**28} < {267 * 3**22}")


def check_cell(N: int, M: int, direct: bool = False) -> dict[str, object]:
    K = 22 * N + M
    A = 28 * N + 3 * M
    q = Fraction(3**K, 2**A)
    carry_ratio = u + v / q - (u + v) / (a**N)
    label = f"cell N={N},M={M}"
    check(label + " is positive (Q<1)", q < 1, f"K={K}, A={A}")
    check(label + " has final upper edge", 1 / q < cap, "exact Fraction comparison")
    check(label + " satisfies full carry band", carry_ratio < cap,
          "exact Fraction comparison")
    check(label + " named dip breaches", 1250 * 2 ** (28 * N) < 267 * 3 ** (22 * N),
          f"r={6*N}, f={22*N}, n={28*N}")
    if direct:
        bits: list[int] = []
        for s, d in E * N + R * M:
            bits.extend([1] * s)
            bits.extend([0] * d)
        direct_carry = carry_from_bits(bits)
        formula_carry = carry_ratio * 3**K
        check(label + " direct carry is integral", formula_carry.denominator == 1)
        check(label + " direct carry equals macro formula",
              direct_carry == formula_carry.numerator, direct_carry.bit_length())

        f = n = 0
        maximum = Fraction(0)
        for s, d in E * N + R * M:
            f += s
            n += s + d
            maximum = max(maximum, Fraction(2**n, 3**f))
        check(label + " every explicit crossing upper edge", maximum < cap,
              "maximum ratio 2^n/3^f compared exactly")
    return {
        "N": N,
        "M": M,
        "K": K,
        "A": A,
        "crossings": 6 * N + M,
        "named_crossing": 6 * N,
        "Q_numerator_bits": q.numerator.bit_length(),
        "Q_denominator_bits": q.denominator.bit_length(),
        "Q_lt_one": q < 1,
        "theta_lt_cap": 1 / q < cap,
        "carry_ratio_lt_cap": carry_ratio < cap,
    }


cells = [
    check_cell(158, 767, direct=True),
    check_cell(419, 2034),
    check_cell(5859, 28442),
]

# ---------------------------------------------------------------------------
# Actual-corner compressed block schedule.  The theta upper bound is a filed
# consumed input; this driver checks its exact rational consequence and every
# integer coordinate of the schedule, not a 3e20-bit exponentiation.
K0 = 205632218873398596256
A0 = 325919355854421968365
H0 = A0 - K0
N0 = 2 * K0 - A0
M0 = 2 * A0 - 3 * K0
r2 = (2 * A0 - K0 + 7) // 8
check("actual-corner compressed counts are positive", N0 > 0 and M0 > 0)
check("actual-corner compressed K total", 2 * N0 + M0 == K0)
check("actual-corner compressed H total", N0 + M0 == H0)
check("r2 is inside the heavy phase", 14 <= r2 <= N0, f"r2={r2}, N0={N0}")
check("14-heavy-block atom breaches", 1250 * 8**14 < 267 * 9**14)
check("filed theta upper bound implies discrepancy upper edge",
      Fraction(1001, 1000) < Fraction(767, 500))
check("corner source records theta in (1,1001/1000)",
      "θ := 2^A/3^K ∈ (1, 1001/1000)" in (
          repo
          / "collatz/research/spine_potential/no_nontrivial_t_cycles_l526/leads/tail_cap_discrepancy_reduction/_index.md"
      ).read_text())

result = {
    "verdict": "PASS" if not failures else "FAIL",
    "control": args.control,
    "sources_sha256": digests,
    "macro": {
        "E": [[s, d] for s, d in E],
        "R": [[s, d] for s, d in R],
        "a": [a.numerator, a.denominator],
        "u": [u.numerator, u.denominator],
        "b": [b.numerator, b.denominator],
        "v": [v.numerator, v.denominator],
        "cap": [cap.numerator, cap.denominator],
        "limit_margin": [margin.numerator, margin.denominator],
    },
    "cells": cells,
    "actual_corner": {
        "K": K0,
        "A": A0,
        "H": H0,
        "heavy_blocks": N0,
        "light_blocks": M0,
        "r2": r2,
    },
    "checks": checks,
    "failures": failures,
}
args.output.parent.mkdir(parents=True, exist_ok=True)
args.output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
print(f"RESULT: {result['verdict']} ({len(checks)-len(failures)}/{len(checks)} checks)")
raise SystemExit(0 if not failures else 1)
