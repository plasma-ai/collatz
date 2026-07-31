#!/usr/bin/env python3
"""Structurally disjoint exact reproduction of Psi_lock.

The author program walks every shortcut time, builds the full depth array, and
uses its suffix maxima together with the cylinder-carry recurrence.  This leg
jumps anchor-to-anchor using v_2, detects pd anchors from record maxima of the
anchor-score stream alone, and computes P and S from raw anchor values and odd
step counts.  Thus orbit generation, pd detection, and height reconstruction
use different primitives.
"""

from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction


CHECKS = 0
FAILURES = 0


def check(name: str, condition: bool, detail: object = "") -> None:
    global CHECKS, FAILURES
    CHECKS += 1
    if not condition:
        FAILURES += 1
    print(("PASS " if condition else "FAIL ") + name +
          (f" -- {detail}" if detail != "" else ""))


def v2(n: int) -> int:
    if n <= 0:
        raise ValueError(n)
    return (n & -n).bit_length() - 1


@dataclass(frozen=True)
class Anchor:
    r: int
    x: int
    d: int
    m: int
    odd_before: int
    gap_after: int | None

    @property
    def score(self) -> int:
        return 3 * self.d - 2 * self.r


def anchor_stream(seed: int, cap: int = 1_000_000) -> list[Anchor]:
    """Jump from one maximal odd-run start to the next, stopping at anchor 1."""
    if seed < 1:
        raise ValueError(seed)
    x, r, odd = seed, 0, 0
    while x % 2 == 0:
        x //= 2
        r += 1
    anchors: list[Anchor] = []
    seen_steps = r
    while seen_steps <= cap:
        d = v2(x + 1)
        m = (x + 1) >> d
        if x == 1:
            anchors.append(Anchor(r, x, d, m, odd, None))
            return anchors
        even_exit = 3**d * m - 1
        g = v2(even_exit)
        anchors.append(Anchor(r, x, d, m, odd, g))
        x = even_exit >> g
        r += d + g
        odd += d
        seen_steps = r
    raise RuntimeError(("step cap", seed, cap))


def analyse(seed: int) -> list[dict[str, object]]:
    anchors = anchor_stream(seed)
    suffix_future = [-10**100] * len(anchors)
    running = -10**100
    for i in range(len(anchors) - 1, -1, -1):
        suffix_future[i] = running
        running = max(running, anchors[i].score)
    rows: list[dict[str, object]] = []
    for i, a in enumerate(anchors[:-1]):
        future_score = suffix_future[i]
        is_pd = a.score >= future_score
        exit_time = a.r + a.d
        q = max(0, future_score + 2 * exit_time)
        if not is_pd or q <= 0:
            continue
        p = Fraction(3**a.odd_before, 1 << a.r)
        # Raw value identity solved for S, no C_N recurrence:
        # x=P(M+S), so S=x/P-M and H=P(1+S)=x-P(M-1).
        s = Fraction(a.x, 1) / p - seed
        h = p * (1 + s)
        if s < 0 or h <= 0 or p * (seed + s) != a.x:
            raise AssertionError((seed, a, p, s, h))
        exponent = (q + 4) // 5
        psi = Fraction((1 << exponent) - 1, 1) / h
        cap = Fraction(a.x + 1, a.m) / h
        rows.append(
            {
                "seed": seed,
                "r": a.r,
                "d": a.d,
                "g": a.gap_after,
                "Q": q,
                "m": a.m,
                "P": p,
                "S": s,
                "H": h,
                "psi": psi,
                "cap": cap,
                "pd_price": 5 * a.d >= q,
                "lock": psi <= seed,
                "cap_ok": psi <= cap,
                "ms_inequality": seed + s <= seed * (1 + s),
                "asymptotic_cap": cap <= Fraction(seed, a.m) + Fraction(1, a.m) / h,
            }
        )
    return rows


def main() -> int:
    count = 0
    violations: list[dict[str, object]] = []
    cap_violations: list[dict[str, object]] = []
    price_violations: list[dict[str, object]] = []
    algebra_violations: list[dict[str, object]] = []
    best = Fraction(0)
    best_row: dict[str, object] | None = None
    m1: list[Fraction] = []
    m8: list[Fraction] = []
    mutation_divisor_one: dict[str, object] | None = None

    for seed in range(1, 4001):
        rows = analyse(seed)
        for row in rows:
            count += 1
            if not row["lock"]:
                violations.append(row)
            if not row["cap_ok"] or not row["asymptotic_cap"]:
                cap_violations.append(row)
            if not row["pd_price"]:
                price_violations.append(row)
            if not row["ms_inequality"]:
                algebra_violations.append(row)
            ratio = row["psi"] / seed
            if ratio > best:
                best, best_row = ratio, row
            if seed <= 2000 and row["m"] == 1:
                m1.append(ratio)
            if seed <= 2000 and row["m"] >= 8:
                m8.append(ratio)
            # Mutation: replace ceil(Q/5) by Q.  The first exact violation is a
            # concrete input demonstrating that the denominator 5 matters.
            mutated = Fraction((1 << row["Q"]) - 1, 1) / row["H"]
            if mutation_divisor_one is None and mutated > seed:
                mutation_divisor_one = {
                    "seed": seed,
                    "r": row["r"],
                    "d": row["d"],
                    "Q": row["Q"],
                    "H": str(row["H"]),
                    "mutated_psi": str(mutated),
                }

    check(
        "anchor-jump reproduction sees exactly 28,133 pd anchors with Q>0",
        count == 28_133,
        {"anchors": count, "seeds": 4000},
    )
    check("Psi_lock holds exactly on every reproduced row", not violations,
          {"violations": len(violations)})
    check("the 5d>=Q citation holds at each anchor's own run point",
          not price_violations, {"violations": len(price_violations)})
    check("M+S<=M(1+S) and S>=0 hold exactly for M>=1",
          not algebra_violations, {"violations": len(algebra_violations)})
    check(
        "Observation Z's exact cap and its M/m+1/(mH) expansion hold",
        not cap_violations,
        {"violations": len(cap_violations)},
    )
    check(
        "exact maximum Psi_lock/M is 1/7 at seed 7",
        best == Fraction(1, 7) and best_row is not None and best_row["seed"] == 7,
        {
            "max_ratio": str(best),
            "seed": None if best_row is None else best_row["seed"],
            "r": None if best_row is None else best_row["r"],
        },
    )
    check(
        "small-mantissa calibration reproduces exactly",
        len(m1) == 557 and len(m8) == 10_077 and max(m1) > max(m8),
        {
            "n_m1": len(m1),
            "max_m1": str(max(m1)),
            "n_m8plus": len(m8),
            "max_m8plus": str(max(m8)),
        },
    )

    boundary_rows = []
    for exponent in (12, 16):
        for delta in (1, 3, 5):
            seed = (1 << exponent) - delta
            rows = analyse(seed)
            boundary_rows.append(
                {
                    "seed": f"2^{exponent}-{delta}",
                    "tested_rows": len(rows),
                    "all_lock": all(row["lock"] for row in rows),
                }
            )
    check(
        "standing boundary family passes the same independently detected lock",
        all(row["tested_rows"] > 0 and row["all_lock"] for row in boundary_rows),
        boundary_rows,
    )

    check(
        "divisor-5 mutation is rejected on a named real anchor",
        mutation_divisor_one is not None,
        {
            "mutation": "replace ceil(Q/5) by Q",
            "failing_input": mutation_divisor_one,
        },
    )

    # A scope attack, not a theorem claim: the exact cap alone proves only that
    # an unbounded lock would require a bounded-m subsequence.  It contains no
    # bound on the gaps or on recurrence density.  Record this logical inventory
    # explicitly so the prose Observation cannot silently acquire either.
    cap_hypotheses = {"bounded_m_subsequence"}
    l579_hypotheses = {"bounded_m_tail", "bounded_gap_tail", "consecutive_tail"}
    check(
        "Observation-Z scope inventory detects the extra L579 hypotheses",
        not l579_hypotheses <= cap_hypotheses,
        {
            "cap_supplies": sorted(cap_hypotheses),
            "L579_tail_exclusion_requires": sorted(l579_hypotheses),
            "failing_reading": "the cap alone says L579 excludes every bounded-bank recurrence",
        },
    )

    print(f"CHECKS={CHECKS} FAILURES={FAILURES}")
    return 1 if FAILURES else 0


if __name__ == "__main__":
    raise SystemExit(main())
