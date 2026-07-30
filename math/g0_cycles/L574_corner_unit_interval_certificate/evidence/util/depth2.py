"""Failing exact evidence for L574's repaired depth-2 outer-box census.

For the two simple low deviation levels ``t < t'`` the base is

    b(t,t') = T (1 + q^t + 2 q^t'),       q = 2/3.

The repaired statement does not call the necessary box
``2 <= t < t' <= 400, t <= 28`` a live inventory.  Instead it tests two
rigorous implications for every pair.  If a covered word satisfies the
Corollary-G2 tail condition and G3, then

    x-F > floor(T) (q^t + 2 q^t') - 2^-15,
    x-F < (floor(T)+1) (q^t + 2 q^t') + 1/2.

The first inequality certifies a LIVE-TESTED pair when its right side exceeds
2^58; the second certifies a NONLIVE-TESTED pair when its right side is at most
2^58.  Exact enumeration partitions the box 9,654 / 741 with no undecided
pair.  The predecessor witness (28,400) is nonlive-tested.

Every claimed count, base decision, witness, and staircase endpoint enters an
exit-determining check.  The ``--expected-*`` options exist for adversarial
mutation probes: changing one expected count must make this leg exit nonzero.
Artifacts are written to ``--out-dir`` (default: ``output`` beside the
top-level evidence entry point).
"""

from __future__ import annotations

import argparse
from fractions import Fraction
from math import comb, factorial
from pathlib import Path


K = 205_632_218_873_398_596_256
A = 325_919_355_854_421_968_365
PB = 1200
SCALE = 1 << PB
Q = Fraction(2, 3)
CUT = 400
LIVE_EDGE = 2**58
CORRECTION_CAP = Fraction(1, 2**15)
EXPECTED_FLOOR_T = 11_235_001_691_093_021_257_301


def ceildiv(a: int, b: int) -> int:
    return -((-a) // b)


def atanh_inv_bounds(n: int, terms: int) -> tuple[int, int]:
    """Directed bounds for 2^PB atanh(1/n), using positive terms."""
    lo = hi = 0
    for k in range(terms):
        denominator = (2 * k + 1) * n ** (2 * k + 1)
        lo += SCALE // denominator
        hi += ceildiv(SCALE, denominator)
    tail_denominator = (2 * terms + 1) * n ** (2 * terms + 1)
    hi += ceildiv(
        SCALE * n * n,
        (n * n - 1) * tail_denominator,
    ) + 1
    return lo, hi


def expm1_bounds(lo: int, hi: int, terms: int = 8) -> tuple[int, int]:
    """Rigorous scaled bounds for exp(u)-1, including the infinite tail."""
    if not 0 < lo <= hi < SCALE:
        raise ArithmeticError("expm1 bound requires 0 < u < 1")
    lower = sum(
        lo**degree // (factorial(degree) * SCALE ** (degree - 1))
        for degree in range(1, terms + 1)
    )
    upper = sum(
        ceildiv(
            hi**degree,
            factorial(degree) * SCALE ** (degree - 1),
        )
        for degree in range(1, terms + 1)
    )
    omitted_degree = terms + 1
    tail_upper = ceildiv(
        hi**omitted_degree,
        factorial(omitted_degree)
        * SCALE ** (omitted_degree - 2)
        * (SCALE - hi),
    )
    return lower, upper + tail_upper


class Checks:
    def __init__(self) -> None:
        self.rows: list[tuple[bool, str, str]] = []

    def check(self, name: str, condition: bool, detail: str = "") -> None:
        ok = bool(condition)
        self.rows.append((ok, name, detail))
        print(f"{'PASS' if ok else 'FAIL'}  {name}"
              + (f"   {detail}" if detail else ""))

    @property
    def ok(self) -> bool:
        return all(ok for ok, _, _ in self.rows)


def threshold(coefficient_exponent: int, distance: Fraction, floor_t: int) -> int:
    """Uniform 89-term staircase threshold at a certified distance."""
    level = 1
    while not (
        89
        * 2**coefficient_exponent
        * 2**level
        * (floor_t + 1)
        * distance.denominator
        < distance.numerator * 3**level
    ):
        level += 1
    return level


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--out-dir",
        type=Path,
        default=Path(__file__).resolve().parents[1] / "output",
    )
    parser.add_argument("--expected-outer", type=int, default=10_395)
    parser.add_argument("--expected-tested-live", type=int, default=9_654)
    parser.add_argument("--expected-nonlive", type=int, default=741)
    args = parser.parse_args()
    args.out_dir.mkdir(parents=True, exist_ok=True)

    checks = Checks()

    # Rebuild the 1200-bit T sandwich without library transcendental calls.
    a3lo, a3hi = atanh_inv_bounds(3, 500)
    a5lo, a5hi = atanh_inv_bounds(5, 500)
    ln2lo, ln2hi = 2 * a3lo, 2 * a3hi
    ln3lo, ln3hi = ln2lo + 2 * a5lo, ln2hi + 2 * a5hi
    ulo = A * ln2lo - K * ln3hi
    uhi = A * ln2hi - K * ln3lo
    checks.check(
        "directed logarithm sandwich gives 0 < u_lo <= u_hi",
        0 < ulo <= uhi,
        f"width={uhi - ulo} ulp of 2^-{PB}",
    )
    elo, ehi = expm1_bounds(ulo, uhi)
    tlo = SCALE * SCALE // ehi
    thi = ceildiv(SCALE * SCALE, elo)
    floor_t = tlo >> PB
    checks.check(
        "certified T sandwich reproduces floor(T)",
        floor_t == (thi >> PB) == EXPECTED_FLOOR_T,
        f"floor(T)={floor_t}; width={thi - tlo} ulp of 2^-{PB}",
    )

    # The (7/3)q^t envelope is necessary only.  It cuts t at 28.
    envelope_tmax = max(
        t
        for t in range(2, 200)
        if (floor_t + 1) * Fraction(7, 3) * Q**t + Fraction(1, 2)
        > LIVE_EDGE
    )
    checks.check(
        "necessary liveness envelope cuts the first level at t<=28",
        envelope_tmax == 28,
        f"envelope_tmax={envelope_tmax}",
    )

    table = [
        "t\tt_prime\tbase_floor\tdistance_lower_num\tdistance_lower_den"
        "\tliveness_test\tlower_floor\tupper_floor"
    ]
    rows: list[dict[str, object]] = []
    straddles: list[tuple[int, int]] = []
    live_tested: list[tuple[int, int]] = []
    nonlive_tested: list[tuple[int, int]] = []
    undecided: list[tuple[int, int]] = []

    for t in range(2, 29):
        for tp in range(t + 1, CUT + 1):
            multiplier = 1 + Q**t + 2 * Q**tp
            blo = tlo * multiplier.numerator // multiplier.denominator
            bhi = ceildiv(
                thi * multiplier.numerator,
                multiplier.denominator,
            )
            base_floor = blo >> PB
            distance: Fraction | None
            if bhi >> PB != base_floor:
                straddles.append((t, tp))
                distance = None
            else:
                frac_lo = Fraction(blo - (base_floor << PB), SCALE)
                frac_hi = Fraction(bhi - (base_floor << PB), SCALE)
                distance = min(frac_lo, 1 - frac_hi)

            shift = Q**t + 2 * Q**tp
            lower = floor_t * shift - CORRECTION_CAP
            upper = (floor_t + 1) * shift + Fraction(1, 2)
            if lower > LIVE_EDGE:
                label = "LIVE-TESTED"
                live_tested.append((t, tp))
            elif upper <= LIVE_EDGE:
                label = "NONLIVE-TESTED"
                nonlive_tested.append((t, tp))
            else:
                label = "UNDECIDED"
                undecided.append((t, tp))

            rows.append(
                {
                    "t": t,
                    "tp": tp,
                    "base_floor": base_floor,
                    "distance": distance,
                    "label": label,
                    "lower": lower,
                    "upper": upper,
                }
            )
            distance_num = "" if distance is None else str(distance.numerator)
            distance_den = "" if distance is None else str(distance.denominator)
            table.append(
                f"{t}\t{tp}\t{base_floor}\t{distance_num}\t{distance_den}"
                f"\t{label}\t{lower.numerator // lower.denominator}"
                f"\t{upper.numerator // upper.denominator}"
            )

    checks.check(
        "outer box has the expected 10395 pairs",
        len(rows) == args.expected_outer,
        f"actual={len(rows)}, expected={args.expected_outer}",
    )
    checks.check(
        "all 10395 base sandwiches avoid integer straddles",
        not straddles,
        f"straddles={len(straddles)}",
    )

    decided = [row for row in rows if row["distance"] is not None]
    worst = min(decided, key=lambda row: row["distance"])
    worst_distance = worst["distance"]
    if not isinstance(worst_distance, Fraction):
        raise ArithmeticError("worst decided distance is not rational")
    checks.check(
        "least certified base distance is >1e-4 at (t,t')=(5,119)",
        (worst["t"], worst["tp"]) == (5, 119)
        and Fraction(1, 10_000) < worst_distance < Fraction(11, 100_000),
        f"pair=({worst['t']},{worst['tp']}), "
        f"distance={worst_distance.numerator}/{worst_distance.denominator}",
    )
    checks.check(
        "no outer-box base is within 1e-6 of an integer",
        all(row["distance"] > Fraction(1, 10**6) for row in decided),
    )

    checks.check(
        "tested liveness census is exactly 9654 live / 741 nonlive / 0 undecided",
        len(live_tested) == args.expected_tested_live
        and len(nonlive_tested) == args.expected_nonlive
        and not undecided,
        "actual="
        f"{len(live_tested)}/{len(nonlive_tested)}/{len(undecided)}, "
        "expected="
        f"{args.expected_tested_live}/{args.expected_nonlive}/0",
    )

    witness = next(
        row for row in rows if (row["t"], row["tp"]) == (28, 400)
    )
    checks.check(
        "predecessor witness (t,t')=(28,400) is NONLIVE-TESTED",
        witness["label"] == "NONLIVE-TESTED"
        and witness["upper"] < LIVE_EDGE,
        f"floor(upper)={witness['upper'].numerator // witness['upper'].denominator}",
    )

    staircase = {
        index: threshold(index - 1, worst_distance, floor_t)
        for index in range(3, 92)
    }
    p3, p91 = staircase[3], staircase[91]
    staircase_tail = sum(
        Fraction(2 ** (index - 1)) * Q ** staircase[index]
        for index in staircase
    )
    checks.check(
        "worst-distance staircase is nondecreasing, has endpoints "
        "P_3=163/P_91=313, and its full 89-term tail is below the margin",
        (p3, p91) == (163, 313)
        and all(
            staircase[index] <= staircase[index + 1]
            for index in range(3, 91)
        )
        and (floor_t + 1) * staircase_tail < worst_distance,
        f"P_3={p3}, P_91={p91}, "
        "tail/margin="
        f"{float((floor_t + 1) * staircase_tail / worst_distance):.6f}",
    )

    low_patterns = {depth: comb(CUT, depth) for depth in range(1, 8)}
    summary = [
        f"outer_pairs={len(rows)}",
        f"base_straddles={len(straddles)}",
        f"tested_live={len(live_tested)}",
        f"tested_nonlive={len(nonlive_tested)}",
        f"undecided={len(undecided)}",
        f"worst_pair={worst['t']},{worst['tp']}",
        "worst_distance_lower="
        f"{worst_distance.numerator}/{worst_distance.denominator}",
        f"staircase_P3={p3}",
        f"staircase_P91={p91}",
        "witness_28_400=" + str(witness["label"]),
        "low_pattern_counts="
        + ",".join(f"{depth}:{count}" for depth, count in low_patterns.items()),
        "",
        "checks:",
        *[
            f"{'PASS' if ok else 'FAIL'}  {name}"
            + (f"   {detail}" if detail else "")
            for ok, name, detail in checks.rows
        ],
        "",
        "ALL CHECKS PASS" if checks.ok else "CHECK FAILURE",
    ]
    (args.out_dir / "depth2.tsv").write_text("\n".join(table) + "\n")
    (args.out_dir / "depth2_summary.txt").write_text("\n".join(summary) + "\n")

    print()
    print("\n".join(summary))
    return 0 if checks.ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
