#!/usr/bin/env python3
"""Exact evidence for the (v,B)-grid finite-to-asymptotic obstruction.

Target filing path:
  collatz/research/spine_potential/no_nontrivial_t_cycles_l526/leads/
  adverse_selection_wald_mechanism/evidence/main.py

What this driver checks
=======================

K1.  The exact word recursion, with the production prefix ``11``, reproduces
     N_25 = 111623.
K2.  Directed budget-grid rounding gives a two-sided count sandwich.  At
     R=65536 and h=40 it reproduces all four recorded production integers.
     A deeper R=16384 run certifies local ratios above 1.85 and above 1.90.
K3.  The climb-prefix/cycle-rotation construction gives an exact integer lower
     bound at h=2000 whose h-th root is greater than 1.90.
K4.  Exact rational interval arithmetic brackets
       p*=log_3(2), H_2(p*), and mu=2**H_2(p*).
     It also proves that the filed exponent 0.8477509 cannot bound the total
     survivor count (the filing gives no restricted referent).
K5.  A subprocess mutates the K1 expected anchor.  It must exit nonzero.

The default run is the full check and takes about three minutes on one CPU.
``--quick`` keeps K1, the production h=40 run, K3--K5, and a smaller deep
diagnostic, but does not claim the full deep-ratio leg.  No floating-point
number is used in a check.  Human-readable decimals are terminating renderings
of rational endpoints only.
"""

from __future__ import annotations

import argparse
import json
import math
import subprocess
import sys
from collections import defaultdict
from fractions import Fraction
from pathlib import Path
from typing import Iterable


# L619 constants, read from the live ledger at commissioning.
FLOOR_T = 11235001691093021257301
D = 5998557454460927500060
BUDGET_NUM = D + 1

# The production cylinder is x == 3 (mod 4), hence parity prefix ``11``.
START_DEPTH = 2
START_F = 2
START_B = 0
ANCHOR_DEPTH = 25
ANCHOR_COUNT = 111623

# Recorded R=65536, h=39/40 directed-grid counts.
PRODUCTION_R = 65536
PRODUCTION_EXPECTED = {
    "ceil": {25: 111618, 39: 500542349, 40: 921637746},
    "floor": {25: 111632, 39: 500674187, 40: 921887483},
}

# Exact brackets to be printed on the lead.
P_BRACKET = (Fraction(6309297, 10_000_000), Fraction(6309298, 10_000_000))
H_BRACKET = (Fraction(9499555, 10_000_000), Fraction(9499556, 10_000_000))
MU_BRACKET = (Fraction(9659065, 5_000_000), Fraction(9659066, 5_000_000))
OLD_UNDEFINED_CAP_EXPONENT = Fraction(8477509, 10_000_000)


def check(label: str, condition: bool, detail: str = "") -> None:
    """Exit-determining assertion with a stable human-readable label."""
    if not condition:
        suffix = f": {detail}" if detail else ""
        raise AssertionError(f"[FAIL] {label}{suffix}")
    print(f"[PASS] {label}" + (f": {detail}" if detail else ""), flush=True)


def ceil_div(a: int, b: int) -> int:
    if b <= 0:
        raise ValueError("ceil_div requires a positive denominator")
    return -(-a // b)


def fraction_text(x: Fraction) -> str:
    return f"{x.numerator}/{x.denominator}"


def terminating_decimal(x: Fraction, digits: int) -> str:
    """Truncate a nonnegative rational, for display only."""
    if x < 0:
        return "-" + terminating_decimal(-x, digits)
    whole, rem = divmod(x.numerator, x.denominator)
    places: list[str] = []
    for _ in range(digits):
        rem *= 10
        digit, rem = divmod(rem, x.denominator)
        places.append(str(digit))
    return f"{whole}." + "".join(places)


def exact_step(k: int, state: tuple[int, int], bit: int) -> tuple[int, int] | None:
    """Append one parity bit to an exact state (f,b), or reject it.

    The input state is at depth k and represents B_k=b/3**f.  ``bit=1`` is
    odd and ``bit=0`` is even.  Both cuts are tested at the new depth.
    """
    f, b = state
    new_f = f + bit
    new_b = 3 * b if bit else b + (1 << k)
    new_k = k + 1
    if (1 << new_k) > 3**new_f:
        return None
    if new_b * FLOOR_T > BUDGET_NUM * 3**new_f:
        return None
    return new_f, new_b


def exact_counts(max_depth: int) -> tuple[dict[int, int], dict[int, dict[tuple[int, int], int]]]:
    """Enumerate the exact production-cylinder census through max_depth."""
    if max_depth < START_DEPTH:
        raise ValueError("max_depth is below the forced prefix")
    states: dict[tuple[int, int], int] = {(START_F, START_B): 1}
    counts = {START_DEPTH: 1}
    layers = {START_DEPTH: dict(states)}
    for k in range(START_DEPTH, max_depth):
        nxt: dict[tuple[int, int], int] = defaultdict(int)
        for state, multiplicity in states.items():
            for bit in (0, 1):
                new_state = exact_step(k, state, bit)
                if new_state is not None:
                    nxt[new_state] += multiplicity
        states = dict(nxt)
        counts[k + 1] = sum(states.values())
        layers[k + 1] = states
    return counts, layers


def enumerate_suffixes(
    depth: int, state: tuple[int, int], length: int
) -> list[tuple[str, tuple[int, int]]]:
    out: list[tuple[str, tuple[int, int]]] = []

    def visit(k: int, current: tuple[int, int], word: str, remaining: int) -> None:
        if remaining == 0:
            out.append((word, current))
            return
        for bit in (0, 1):
            new_state = exact_step(k, current, bit)
            if new_state is not None:
                visit(k + 1, new_state, word + str(bit), remaining - 1)

    visit(depth, state, "", length)
    return out


def obstruction_witness() -> dict[str, object]:
    """Return the normalized scalar-submultiplicativity witness.

    M_n means the number of length-n continuations after the forced ``11``.
    """
    first = enumerate_suffixes(START_DEPTH, (START_F, START_B), 4)
    rows: list[dict[str, object]] = []
    total = 0
    for word, state in first:
        continuations = enumerate_suffixes(START_DEPTH + 4, state, 4)
        count = len(continuations)
        total += count
        rows.append(
            {
                "first_suffix": word,
                "endpoint_f": state[0],
                "endpoint_b": state[1],
                "four_step_continuations": count,
                "continuation_words": [w for w, _ in continuations],
            }
        )
    m4 = len(first)
    m8 = total
    check("normalized submultiplicativity fails", m8 > m4 * m4,
          f"M_8={m8} > M_4^2={m4*m4}")
    check("witness integers are pinned", (m4, m8) == (5, 31))
    return {"M_4": m4, "M_8": m8, "endpoint_rows": rows}


def wordwise_grid_audit(resolution: int, depth: int = 25) -> dict[str, int]:
    """Independently audit both grid directions on every descent-only word.

    Unlike ``grid_counts``, this routine never merges grid cells and does not
    prune on the budget.  It walks the complete height-surviving cylinder to
    the requested depth and compares the exact budget predicate with both
    rounded predicates word by word.
    """
    # k, f, b, ceil-cell, floor-cell
    stack = [(START_DEPTH, START_F, START_B, 0, 0)]
    tallies = {
        "descent_only": 0,
        "exact": 0,
        "ceil": 0,
        "floor": 0,
        "ceil_not_exact": 0,
        "exact_not_floor": 0,
    }
    powers3 = [1]
    for _ in range(depth + 2):
        powers3.append(powers3[-1] * 3)

    while stack:
        k, f, b, q_ceil, q_floor = stack.pop()
        if k == depth:
            tallies["descent_only"] += 1
            exact_ok = b * FLOOR_T <= BUDGET_NUM * powers3[f]
            ceil_ok = q_ceil <= resolution
            floor_ok = q_floor <= resolution
            tallies["exact"] += int(exact_ok)
            tallies["ceil"] += int(ceil_ok)
            tallies["floor"] += int(floor_ok)
            tallies["ceil_not_exact"] += int(ceil_ok and not exact_ok)
            tallies["exact_not_floor"] += int(exact_ok and not floor_ok)
            continue

        new_k = k + 1
        # Odd branch: height increases, exact B and both grid cells are fixed.
        stack.append((new_k, f + 1, 3 * b, q_ceil, q_floor))

        # Even branch exists only if the exact height cut survives.
        if (1 << new_k) <= powers3[f]:
            num = (1 << k) * resolution * FLOOR_T
            den = powers3[f] * BUDGET_NUM
            stack.append(
                (
                    new_k,
                    f,
                    b + (1 << k),
                    q_ceil + ceil_div(num, den),
                    q_floor + num // den,
                )
            )

    check("wordwise audit descent-only production count",
          tallies["descent_only"] == 573162)
    check("wordwise ceil grid is a subset of exact survivors",
          tallies["ceil_not_exact"] == 0)
    check("wordwise floor grid contains every exact survivor",
          tallies["exact_not_floor"] == 0)
    return tallies


def grid_counts(
    resolution: int,
    max_depth: int,
    rounding: str,
    checkpoints: Iterable[int],
) -> tuple[dict[int, int], dict[int, int]]:
    """Directed-rounding budget-grid count.

    ``rounding='ceil'`` stores an upper representative for every true budget,
    so every accepted grid path is a true path and its total is a LOWER count.
    ``rounding='floor'`` stores a lower representative, so every true path is
    retained and its total is an UPPER count.  Height/f are kept exact.
    """
    if rounding not in {"ceil", "floor"}:
        raise ValueError("rounding must be ceil or floor")
    if resolution <= 0:
        raise ValueError("resolution must be positive")
    wanted = set(checkpoints)
    states: dict[tuple[int, int], int] = {(START_F, 0): 1}
    counts = {START_DEPTH: 1}
    state_counts = {START_DEPTH: 1}
    powers3 = [1]
    for _ in range(max_depth + 2):
        powers3.append(powers3[-1] * 3)

    for k in range(START_DEPTH, max_depth):
        nxt: dict[tuple[int, int], int] = defaultdict(int)
        new_k = k + 1
        pow2_new = 1 << new_k
        increment_num = (1 << k) * resolution * FLOOR_T
        shifts: dict[int, int] = {}
        even_ok: dict[int, bool] = {}

        for (f, q), multiplicity in states.items():
            # Odd: height strictly increases, budget is unchanged.
            nxt[(f + 1, q)] += multiplicity

            ok = even_ok.get(f)
            if ok is None:
                ok = pow2_new <= powers3[f]
                even_ok[f] = ok
            if not ok:
                continue
            shift = shifts.get(f)
            if shift is None:
                den = powers3[f] * BUDGET_NUM
                if rounding == "ceil":
                    shift = ceil_div(increment_num, den)
                else:
                    shift = increment_num // den
                shifts[f] = shift
            new_q = q + shift
            if new_q <= resolution:
                nxt[(f, new_q)] += multiplicity

        states = dict(nxt)
        counts[new_k] = sum(states.values())
        state_counts[new_k] = len(states)
        if new_k in wanted:
            print(
                f"[GRID] rounding={rounding} R={resolution} h={new_k} "
                f"count={counts[new_k]} states={state_counts[new_k]}",
                flush=True,
            )
    return counts, state_counts


# Rational interval utilities.  Intervals are closed and endpoints exact.
Interval = tuple[Fraction, Fraction]
INTERVAL_DENOMINATOR = 10**30


def interval_add(x: Interval, y: Interval) -> Interval:
    return x[0] + y[0], x[1] + y[1]


def interval_neg(x: Interval) -> Interval:
    return -x[1], -x[0]


def interval_mul(x: Interval, y: Interval) -> Interval:
    values = (x[0] * y[0], x[0] * y[1], x[1] * y[0], x[1] * y[1])
    return min(values), max(values)


def interval_div_positive(x: Interval, y: Interval) -> Interval:
    if y[0] <= 0:
        raise ValueError("divisor interval is not positive")
    return interval_mul(x, (1 / y[1], 1 / y[0]))


def outward_round(
    x: Interval, denominator: int = INTERVAL_DENOMINATOR
) -> Interval:
    """Round an interval outward to a fixed rational mesh.

    This is not a numerical assumption: both directions use integer
    floor/ceiling.  It prevents exact-Fraction denominators from exploding
    when one certified transcendental interval is fed into the next.
    """
    lo_num = x[0].numerator * denominator // x[0].denominator
    hi_num = ceil_div(x[1].numerator * denominator, x[1].denominator)
    return Fraction(lo_num, denominator), Fraction(hi_num, denominator)


def log_fraction_interval(x: Fraction, terms: int = 60) -> Interval:
    """Rigorous log(x) by the atanh series, using exact Fractions."""
    if x <= 0:
        raise ValueError("log input must be positive")
    y = (x - 1) / (x + 1)
    y2 = y * y
    power = y
    partial = Fraction(0)
    for j in range(terms):
        partial += 2 * power / (2 * j + 1)
        power *= y2
    # |2 sum_{j>=terms} y^(2j+1)/(2j+1)|
    absolute_tail = (
        2
        * abs(y) ** (2 * terms + 1)
        / ((2 * terms + 1) * (1 - y2))
    )
    if y >= 0:
        return partial, partial + absolute_tail
    return partial - absolute_tail, partial


def log_interval(x: Interval, terms: int = 45) -> Interval:
    if x[0] <= 0:
        raise ValueError("log interval is not positive")
    lo = log_fraction_interval(x[0], terms)[0]
    hi = log_fraction_interval(x[1], terms)[1]
    return lo, hi


def exp_positive_interval(x: Interval, terms: int = 45) -> Interval:
    """Rigorous exp on a positive interval by Taylor plus geometric tail."""
    if x[0] < 0:
        raise ValueError("this exp routine expects a nonnegative interval")

    def partial_at(t: Fraction) -> tuple[Fraction, Fraction]:
        term = Fraction(1)
        partial = term
        for k in range(1, terms + 1):
            term *= t / k
            partial += term
        first_omitted = term * t / (terms + 1)
        ratio_bound = t / (terms + 2)
        if ratio_bound >= 1:
            raise ValueError("Taylor tail ratio bound failed")
        remainder_bound = first_omitted / (1 - ratio_bound)
        return partial, partial + remainder_bound

    lo_partial, _ = partial_at(x[0])
    _, hi_bound = partial_at(x[1])
    return lo_partial, hi_bound


def entropy_constant_certificate() -> dict[str, object]:
    ln2 = outward_round(log_fraction_interval(Fraction(2), 80))
    ln3 = outward_round(log_fraction_interval(Fraction(3), 80))
    p = outward_round(interval_div_positive(ln2, ln3))
    q = (1 - p[1], 1 - p[0])
    ln_p = outward_round(log_interval(p))
    ln_q = outward_round(log_interval(q))
    h_natural = outward_round(interval_add(
        interval_neg(interval_mul(p, ln_p)),
        interval_neg(interval_mul(q, ln_q)),
    ))
    h_binary = outward_round(interval_div_positive(h_natural, ln2))
    mu = outward_round(exp_positive_interval(h_natural))

    check("p*=log_3(2) bracket certified",
          P_BRACKET[0] < p[0] <= p[1] < P_BRACKET[1],
          f"[{fraction_text(P_BRACKET[0])}, {fraction_text(P_BRACKET[1])}]")
    check("H_2(p*) bracket certified",
          H_BRACKET[0] < h_binary[0] <= h_binary[1] < H_BRACKET[1],
          f"[{fraction_text(H_BRACKET[0])}, {fraction_text(H_BRACKET[1])}]")
    check("mu bracket certified",
          MU_BRACKET[0] < mu[0] <= mu[1] < MU_BRACKET[1],
          f"[{fraction_text(MU_BRACKET[0])}, {fraction_text(MU_BRACKET[1])}]")
    check("corrected mu band has width <= 10^-6",
          MU_BRACKET[1] - MU_BRACKET[0] <= Fraction(1, 1_000_000))
    check("0.8477509 exponent is below the total-count rate",
          OLD_UNDEFINED_CAP_EXPONENT < H_BRACKET[0])

    log_19_10 = outward_round(log_fraction_interval(Fraction(19, 10), 60))
    log2_19_10 = outward_round(interval_div_positive(log_19_10, ln2))
    check("1.90 base already exceeds the undefined cap base",
          log2_19_10[0] > OLD_UNDEFINED_CAP_EXPONENT)

    return {
        "p_star_exact_definition": "log(2)/log(3)",
        "p_star_bracket": [fraction_text(x) for x in P_BRACKET],
        "p_star_decimal_bracket": [
            terminating_decimal(P_BRACKET[0], 7),
            terminating_decimal(P_BRACKET[1], 7),
        ],
        "entropy_exact_definition": "H_2(log(2)/log(3))",
        "entropy_bracket": [fraction_text(x) for x in H_BRACKET],
        "entropy_decimal_bracket": [
            terminating_decimal(H_BRACKET[0], 7),
            terminating_decimal(H_BRACKET[1], 7),
        ],
        "mu_exact_definition": "2**H_2(log(2)/log(3))",
        "mu_bracket": [fraction_text(x) for x in MU_BRACKET],
        "mu_decimal_bracket": [
            terminating_decimal(MU_BRACKET[0], 7),
            terminating_decimal(MU_BRACKET[1], 7),
        ],
        "internal_interval_widths": {
            "p": fraction_text(p[1] - p[0]),
            "H": fraction_text(h_binary[1] - h_binary[0]),
            "mu": fraction_text(mu[1] - mu[0]),
        },
        "undefined_entropy_cap_exponent": fraction_text(
            OLD_UNDEFINED_CAP_EXPONENT
        ),
        "undefined_cap_total_count_verdict": (
            "refuted as a total-N_h cap; no restricted referent is defined "
            "on the filed lead"
        ),
    }


def minimal_positive_height_ones(length: int) -> int:
    """Least f with 3**f > 2**length, by exact integer comparisons."""
    lo, hi = 0, length
    target = 1 << length
    while lo < hi:
        mid = (lo + hi) // 2
        if 3**mid > target:
            hi = mid
        else:
            lo = mid + 1
    return lo


def climb_prefix_certificate(depth: int = 2000) -> dict[str, object]:
    """Exact finite certificate for the proof's constructive lower bound."""
    selected: tuple[int, int] | None = None
    for m in range(2, depth):
        n = depth - m
        # Every even payment is at most (2/3)^m; use n as a safe count.
        # The still simpler depth bound is what the proof dossier uses.
        if depth * (1 << m) * FLOOR_T < BUDGET_NUM * 3**m:
            selected = (m, n)
            break
    if selected is None:
        raise AssertionError("no climb prefix found")
    m, n = selected
    f = minimal_positive_height_ones(n)
    choose = math.comb(n, f)
    ballot_lower = ceil_div(choose, n)

    check("climb prefix includes production prefix 11", m >= 2)
    check("climb-prefix budget inequality is strict",
          depth * (1 << m) * FLOOR_T < BUDGET_NUM * 3**m)
    check("tail total height is positive", 3**f > (1 << n))
    check("chosen f is minimal positive-height count",
          f == 0 or 3 ** (f - 1) <= (1 << n))
    # N_h >= ballot_lower by the proved rotation construction.
    check("constructive lower bound has h-th root > 1.90",
          ballot_lower * 10**depth > 19**depth,
          f"h={depth}, m={m}, n={n}, f={f}")

    return {
        "depth": depth,
        "odd_climb_length": m,
        "tail_length": n,
        "tail_ones": f,
        "binomial": str(choose),
        "cycle_rotation_lower_bound": str(ballot_lower),
        "certified_root_lower_bound": "19/10",
        "root_comparison": (
            f"{ballot_lower} * 10^{depth} > 19^{depth}"
        ),
        "strict_budget_comparison": (
            f"{depth}*2^{m}*{FLOOR_T} < {BUDGET_NUM}*3^{m}"
        ),
    }


def ratio_row(
    depth: int, lower: dict[int, int], upper: dict[int, int]
) -> dict[str, object]:
    lo = Fraction(lower[depth], upper[depth - 1])
    hi = Fraction(upper[depth], lower[depth - 1])
    return {
        "depth": depth,
        "lower": fraction_text(lo),
        "upper": fraction_text(hi),
        "lower_decimal_truncated": terminating_decimal(lo, 10),
        "upper_decimal_truncated": terminating_decimal(hi, 10),
    }


def run_grid_leg(quick: bool) -> dict[str, object]:
    production_checkpoints = (25, 39, 40)
    prod_lower, prod_lower_states = grid_counts(
        PRODUCTION_R, 40, "ceil", production_checkpoints
    )
    prod_upper, prod_upper_states = grid_counts(
        PRODUCTION_R, 40, "floor", production_checkpoints
    )
    for rounding, counts in (("ceil", prod_lower), ("floor", prod_upper)):
        for depth, expected in PRODUCTION_EXPECTED[rounding].items():
            check(
                f"production grid integer {rounding} h={depth}",
                counts[depth] == expected,
                f"got {counts[depth]}, expected {expected}",
            )
    check("production grid brackets exact anchor",
          prod_lower[25] <= ANCHOR_COUNT <= prod_upper[25])
    wordwise = wordwise_grid_audit(PRODUCTION_R, 25)
    check("wordwise audit exact count matches K1",
          wordwise["exact"] == ANCHOR_COUNT)
    check("wordwise audit ceil count matches merged grid",
          wordwise["ceil"] == prod_lower[25])
    check("wordwise audit floor count matches merged grid",
          wordwise["floor"] == prod_upper[25])

    production_ratio = ratio_row(40, prod_lower, prod_upper)
    check(
        "recorded production ratio enclosure reproduced",
        production_ratio["lower"]
        == "921637746/500674187"
        and production_ratio["upper"]
        == "921887483/500542349",
    )

    if quick:
        deep_r, deep_h = 4096, 100
        deep_points = (40, 60, 80, 100)
    else:
        deep_r, deep_h = 16384, 200
        deep_points = (40, 60, 80, 100, 120, 150, 180, 200)
    deep_lower, deep_lower_states = grid_counts(
        deep_r, deep_h, "ceil", deep_points
    )
    deep_upper, deep_upper_states = grid_counts(
        deep_r, deep_h, "floor", deep_points
    )
    for h in range(START_DEPTH, deep_h + 1):
        check_label = h in deep_points
        if deep_lower[h] > deep_upper[h]:
            raise AssertionError(f"grid sandwich reversed at h={h}")
        if check_label:
            print(
                f"[PASS] deep count sandwich h={h}: "
                f"{deep_lower[h]} <= N_h <= {deep_upper[h]}",
                flush=True,
            )

    check("deep certified local ratio exceeds 1.85 at h=60",
          100 * deep_lower[60] > 185 * deep_upper[59])
    if not quick:
        check("deep certified local ratio exceeds 1.90 at h=120",
              10 * deep_lower[120] > 19 * deep_upper[119])
        check("grid refinement nests at h=40",
              deep_lower[40] <= prod_lower[40]
              <= prod_upper[40] <= deep_upper[40])
    else:
        print(
            "[QUICK] the R=16384, h=200 leg (including the >1.90 local "
            "ratio certificate) is intentionally not run",
            flush=True,
        )

    return {
        "production": {
            "resolution": PRODUCTION_R,
            "counts": {
                "lower_ceil": {
                    str(h): prod_lower[h] for h in production_checkpoints
                },
                "upper_floor": {
                    str(h): prod_upper[h] for h in production_checkpoints
                },
            },
            "state_counts": {
                "lower_ceil": {
                    str(h): prod_lower_states[h] for h in production_checkpoints
                },
                "upper_floor": {
                    str(h): prod_upper_states[h] for h in production_checkpoints
                },
            },
            "ratio_h40": production_ratio,
            "wordwise_direction_audit_h25": wordwise,
        },
        "deep": {
            "scope": "quick diagnostic" if quick else "full certificate",
            "resolution": deep_r,
            "max_depth": deep_h,
            "ratio_enclosures": [
                ratio_row(h, deep_lower, deep_upper) for h in deep_points
            ],
            "count_enclosures": [
                {
                    "depth": h,
                    "lower_ceil": deep_lower[h],
                    "upper_floor": deep_upper[h],
                    "lower_states": deep_lower_states[h],
                    "upper_states": deep_upper_states[h],
                }
                for h in deep_points
            ],
        },
    }


def planted_control_mode() -> None:
    """Deliberately wrong anchor: this mode must terminate nonzero."""
    counts, _ = exact_counts(ANCHOR_DEPTH)
    mutated_expected = ANCHOR_COUNT + 1
    check(
        "PLANTED mutated K1 anchor",
        counts[ANCHOR_DEPTH] == mutated_expected,
        f"got {counts[ANCHOR_DEPTH]}, planted expected {mutated_expected}",
    )


def run_planted_control() -> dict[str, object]:
    proc = subprocess.run(
        [sys.executable, str(Path(__file__).resolve()), "--planted-control"],
        text=True,
        capture_output=True,
        check=False,
    )
    check("K5 planted control exits nonzero", proc.returncode != 0,
          f"returncode={proc.returncode}")
    combined = (proc.stdout + proc.stderr).strip()
    check("K5 failure names planted anchor",
          "PLANTED mutated K1 anchor" in combined)
    diagnostic = next(
        (
            line
            for line in reversed(combined.splitlines())
            if "PLANTED mutated K1 anchor" in line
        ),
        "planted anchor failure detected",
    )
    return {
        "command": "python evidence/main.py --planted-control",
        "returncode": proc.returncode,
        "diagnostic": diagnostic,
    }


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--out",
        type=Path,
        default=Path(__file__).with_name("output") / "result.json",
        help="JSON destination (default: output/result.json beside this driver)",
    )
    parser.add_argument(
        "--quick",
        action="store_true",
        help="run a smaller deep diagnostic; default is the full certificate",
    )
    parser.add_argument(
        "--planted-control",
        action="store_true",
        help=argparse.SUPPRESS,
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    if args.planted_control:
        planted_control_mode()
        return

    print("Exact (v,B)-grid obstruction evidence", flush=True)
    print(f"scope={'quick' if args.quick else 'full'}", flush=True)
    print(f"python={sys.version.split()[0]}", flush=True)

    counts, layers = exact_counts(ANCHOR_DEPTH)
    check(
        "K1 exact production anchor",
        counts[ANCHOR_DEPTH] == ANCHOR_COUNT,
        f"N_25={counts[ANCHOR_DEPTH]}",
    )
    check(
        "exact state multiplicities sum to anchor",
        sum(layers[ANCHOR_DEPTH].values()) == ANCHOR_COUNT,
    )
    witness = obstruction_witness()
    entropy = entropy_constant_certificate()
    lower = climb_prefix_certificate()
    grid = run_grid_leg(args.quick)
    control = run_planted_control()

    # K4's finite contradiction combines K3 (>1.90^h) with the exact
    # log2(1.90)>0.8477509 interval check above.
    check(
        "K4 undefined 0.8477509 cap refuted for total N_h at h=2000",
        lower["depth"] == 2000
        and lower["certified_root_lower_bound"] == "19/10",
    )

    result = {
        "scope": "quick" if args.quick else "full",
        "model": {
            "forced_prefix": "11",
            "start_depth": START_DEPTH,
            "budget_threshold": f"{BUDGET_NUM}/{FLOOR_T}",
            "survival_cuts": [
                "2^k <= 3^f",
                f"b*{FLOOR_T} <= {BUDGET_NUM}*3^f",
            ],
        },
        "K1_anchor": {
            "depth": ANCHOR_DEPTH,
            "count": counts[ANCHOR_DEPTH],
            "exact_counts_2_through_25": {
                str(h): counts[h] for h in range(START_DEPTH, ANCHOR_DEPTH + 1)
            },
        },
        "K2_grid": grid,
        "submultiplicativity_obstruction": witness,
        "K3_climb_prefix": lower,
        "K4_entropy_and_band": entropy,
        "K5_planted_control": control,
        "fugacity_scope": {
            "covered": (
                "the proof dossier covers only the explicitly defined "
                "terminal-height weight W_h(z)=sum_survivors z^v_h"
            ),
            "not_covered": (
                "the filed R=4096 cocycle says its fugacity marks budget mass "
                "but supplies neither a definition/evidence leg nor an "
                "identification with W_h(z)"
            ),
            "exact_gaps": [
                "weight-identification theorem",
                "ordering theorem for z>1 rounded partition functions",
            ],
        },
    }
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(f"[OUTPUT] {args.out}", flush=True)
    print(
        "[BAND] mu in "
        f"[{fraction_text(MU_BRACKET[0])}, {fraction_text(MU_BRACKET[1])}] "
        "= [1.9318130, 1.9318132]",
        flush=True,
    )
    print("[PASS] all requested full-scope checks completed"
          if not args.quick else "[PASS] all requested quick-scope checks completed")


if __name__ == "__main__":
    main()
