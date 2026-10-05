#!/usr/bin/env python3
"""Exact finite probe for the zero-loss descent lead.

All verdict-bearing comparisons use Python integers or Fraction.  Floating
logarithms are emitted only as descriptive Poisson coordinates.
"""

from __future__ import annotations

import argparse
import json
import math
import random
from dataclasses import dataclass
from fractions import Fraction
from pathlib import Path


SPINE = (
    (3, 2),
    (5, 3),
    (8, 5),
    (19, 12),
    (27, 17),
    (46, 29),
    (65, 41),
    (84, 53),
    (149, 94),
)

ROUTE_LADDER = (
    (1, 1),
    (2, 1),
    (3, 2),
    (8, 5),
    (19, 12),
    (27, 17),
    (46, 29),
    (65, 41),
    (84, 53),
    (149, 94),
)


def err(rung: tuple[int, int]) -> int:
    a, k = rung
    return (1 << a) - 3**k


def absrep(x: int, modulus: int) -> int:
    r = x % modulus
    return min(r, modulus - r)


def frac_json(x: Fraction) -> dict[str, int]:
    return {"numerator": x.numerator, "denominator": x.denominator}


def exponent_period_at_most(modulus: int, cap: int) -> int | None:
    """Return ord_modulus(2) if it is <= cap, otherwise None."""
    if modulus == 1:
        return 1
    x = 1
    for period in range(1, cap + 1):
        x = (2 * x) % modulus
        if x == 1:
            return period
    return None


def binomial_upper_tail(n: int, k: int) -> Fraction:
    return Fraction(sum(math.comb(n, j) for j in range(k, n + 1)), 1 << n)


@dataclass(frozen=True)
class Pair:
    index: int
    previous: tuple[int, int]
    current: tuple[int, int]

    @property
    def ap(self) -> int:
        return self.previous[0]

    @property
    def kp(self) -> int:
        return self.previous[1]

    @property
    def a(self) -> int:
        return self.current[0]

    @property
    def k(self) -> int:
        return self.current[1]

    @property
    def ep(self) -> int:
        return err(self.previous)

    @property
    def e(self) -> int:
        return err(self.current)

    @property
    def dp(self) -> int:
        return abs(self.ep)

    @property
    def d(self) -> int:
        return abs(self.e)

    @property
    def step_a(self) -> int:
        return self.a - self.ap

    @property
    def step_k(self) -> int:
        return self.k - self.kp

    @property
    def eprime(self) -> int:
        return (1 << self.step_a) - 3**self.step_k


def spine_pairs() -> list[Pair]:
    # The survey's seven law pairs deliberately start at (5,3)->(8,5).
    return [Pair(i, SPINE[i - 1], SPINE[i]) for i in range(2, len(SPINE))]


def family_state(pair: Pair, sign: int, b: int, t: int) -> int:
    return (
        sign
        * pow(3, b, pair.d)
        * pow(pair.dp, -1, pair.d)
        * pow(2, t, pair.d)
    ) % pair.d


def received_state(pair: Pair, sign: int, b: int, t: int) -> int:
    return (
        -sign
        * pow(3, b, pair.dp)
        * pow(pair.eprime, -1, pair.dp)
        * pow(2, t - pair.ap, pair.dp)
    ) % pair.dp


def law_cell(pair: Pair, sign: int, b: int, t: int) -> dict[str, object]:
    monomial = (3**b) * (1 << t)
    y = family_state(pair, sign, b, t)
    numerator = y * pair.dp - sign * monomial
    d1_divides = numerator % pair.e == 0
    s_value = numerator // pair.e if d1_divides else 0
    d1_nonzero = d1_divides and s_value != 0

    rhs = -sign * pow(3, b, pair.dp) * pow(2, t - pair.ap, pair.dp)
    d2 = d1_divides and (pair.eprime * s_value - rhs) % pair.dp == 0

    d2f = True
    if pair.index >= 2:
        pp = SPINE[pair.index - 2]
        epp = err(pp)
        a_prev = pair.ap - pp[0]
        c_prev = pair.kp - pp[1]
        ep_prev = (1 << a_prev) - 3**c_prev
        q_value = 3**c_prev * pair.eprime * s_value
        rhs_f = sign * (3**b) * ep_prev * pow(2, t - a_prev, pair.dp)
        d2f = d1_divides and (q_value * epp - rhs_f) % pair.dp == 0

    chi = received_state(pair, sign, b, t)
    mchi = min(chi, pair.dp - chi)
    yabs = min(y, pair.d - y)
    d4a = yabs * pair.dp <= mchi * pair.d + monomial
    d4b = mchi * pair.d <= yabs * pair.dp + monomial

    # Mutations are supposed to break D2, so True means the mutation
    # accidentally survives at this offset.
    m1_survives = ((pair.eprime + 2) * s_value - rhs) % pair.dp == 0
    rhs_m2 = -sign * pow(3, b, pair.dp) * pow(
        2, t - (pair.ap - 1), pair.dp
    )
    m2_survives = (pair.eprime * s_value - rhs_m2) % pair.dp == 0

    return {
        "t": t,
        "y": y,
        "S": s_value,
        "m_chi": mchi,
        "D1_divides": d1_divides,
        "D1_nonzero": d1_nonzero,
        "D2": d2,
        "D2f": d2f,
        "D4a": d4a,
        "D4b": d4b,
        "M1_survives": m1_survives,
        "M2_survives": m2_survives,
    }


def random_arc_minimum(
    pair: Pair, sign: int, b: int, start: int, width: int
) -> int:
    base = (
        -sign * pow(3, b, pair.dp) * pow(pair.eprime, -1, pair.dp)
    ) % pair.dp
    return min(
        absrep(base * pow(2, start + t, pair.dp), pair.dp)
        for t in range(width)
    )


def run_p2(max_offset: int, random_arcs: int) -> dict[str, object]:
    if max_offset != 256:
        raise ValueError("the registered run requires --max-offset 256")
    rng = random.Random(0xE104)
    widths = (16, 64, 256)
    cells: list[dict[str, object]] = []
    core_failures: list[str] = []
    mutation_failures: list[str] = []
    repaired_m5_failures: list[str] = []
    literal_m5_agreements: list[str] = []
    poisson_unique: dict[tuple[int, int, int], bool] = {}
    thresholds: list[dict[str, object]] = []
    anchors: list[dict[str, object]] = []

    for pair in spine_pairs():
        b_values = (0, 1) if pair.current == (149, 94) else (0,)
        for sign in (1, -1):
            for b in b_values:
                anchor = law_cell(pair, sign, b, 0)
                anchors.append(
                    {
                        "pair": [pair.previous, pair.current],
                        "sign": sign,
                        "b": b,
                        "family_t0": anchor["y"],
                        "arc_t0": anchor["m_chi"],
                    }
                )
                for width in widths:
                    law = [
                        law_cell(pair, sign, b, t) for t in range(width)
                    ]
                    law_ok = all(
                        all(
                            bool(row[key])
                            for key in (
                                "D1_divides",
                                "D1_nonzero",
                                "D2",
                                "D2f",
                                "D4a",
                                "D4b",
                            )
                        )
                        for row in law
                    )
                    if not law_ok:
                        core_failures.append(
                            f"{pair.previous}->{pair.current}/s={sign}/b={b}/T={width}"
                        )

                    m1_bites = any(not bool(row["M1_survives"]) for row in law)
                    m2_bites = any(not bool(row["M2_survives"]) for row in law)
                    if not (m1_bites and m2_bites):
                        mutation_failures.append(
                            f"{pair.previous}->{pair.current}/s={sign}/b={b}/T={width}"
                        )

                    fam_min = min(int(row["y"]) if int(row["y"]) <= pair.d // 2
                                  else pair.d - int(row["y"]) for row in law)
                    arc_min = min(int(row["m_chi"]) for row in law)
                    diff = abs(
                        Fraction(fam_min, pair.d) - Fraction(arc_min, pair.dp)
                    )
                    fuzz = Fraction((3**b) * (1 << width), pair.d * pair.dp)
                    minima_ok = diff <= fuzz
                    if not minima_ok:
                        core_failures.append(
                            "minima/"
                            f"{pair.previous}->{pair.current}/s={sign}/b={b}/T={width}"
                        )

                    period = exponent_period_at_most(pair.dp, width)
                    saturated = period is not None and width >= period
                    starts: list[int] = []
                    random_results: list[dict[str, object]] = []
                    for _ in range(random_arcs):
                        start = rng.randrange(
                            0, max(1024, 8 * width, 8 * pair.dp.bit_length())
                        )
                        starts.append(start)
                        random_min = random_arc_minimum(
                            pair, sign, b, start, width
                        )
                        random_diff = abs(
                            Fraction(fam_min, pair.d)
                            - Fraction(random_min, pair.dp)
                        )
                        agrees = random_diff <= fuzz
                        random_results.append(
                            {
                                "start": start,
                                "minimum": random_min,
                                "agrees_with_family_within_fuzz": agrees,
                            }
                        )
                    literal_agrees = bool(random_results[0][
                        "agrees_with_family_within_fuzz"
                    ])
                    if literal_agrees:
                        literal_m5_agreements.append(
                            f"{pair.previous}->{pair.current}/s={sign}/b={b}/T={width}"
                        )
                    repaired_has_teeth = saturated or any(
                        not bool(row["agrees_with_family_within_fuzz"])
                        for row in random_results
                    )
                    if not repaired_has_teeth:
                        repaired_m5_failures.append(
                            f"{pair.previous}->{pair.current}/s={sign}/b={b}/T={width}"
                        )

                    below_poisson = 2 * width * arc_min < pair.dp
                    # Unordered signs duplicate the same datum; retain one.
                    if sign == 1 and not saturated:
                        poisson_unique[(pair.index, b, width)] = below_poisson
                    base_v = width.bit_length() - 1
                    thresholds.append(
                        {
                            "pair": [pair.previous, pair.current],
                            "sign": sign,
                            "b": b,
                            "T": width,
                            "hits": {
                                str(v): arc_min * (1 << v) < pair.dp
                                for v in range(base_v - 2, base_v + 11)
                            },
                        }
                    )
                    cells.append(
                        {
                            "pair": [pair.previous, pair.current],
                            "sign": sign,
                            "b": b,
                            "T": width,
                            "law_ok": law_ok,
                            "M1_bites": m1_bites,
                            "M2_bites": m2_bites,
                            "family_minimum": fam_min,
                            "arc_minimum": arc_min,
                            "normalized_difference": frac_json(diff),
                            "allowed_fuzz": frac_json(fuzz),
                            "minima_ok": minima_ok,
                            "period_if_at_most_T": period,
                            "saturated": saturated,
                            "below_uniform_minimum_scale": below_poisson,
                            "v_arc_approx": (
                                math.log2(pair.dp) - math.log2(arc_min)
                                if arc_min
                                else None
                            ),
                            "random_arcs": random_results,
                            "literal_M5_first_arc_breaks": not literal_agrees,
                            "repaired_M5_has_position_teeth": repaired_has_teeth,
                        }
                    )

    n_poisson = len(poisson_unique)
    k_poisson = sum(poisson_unique.values())
    tail = (
        binomial_upper_tail(n_poisson, k_poisson)
        if n_poisson
        else Fraction(1)
    )
    enemy_signal = (
        n_poisson > 0
        and 3 * k_poisson >= 2 * n_poisson
        and tail <= Fraction(1, 16)
    )
    return {
        "domain": {
            "spine": SPINE,
            "pair_count": len(spine_pairs()),
            "widths": widths,
            "signs": [-1, 1],
            "last_rung_b_values": [0, 1],
            "cell_count": len(cells),
        },
        "cells": cells,
        "anchors_t0": anchors,
        "threshold_sweeps": thresholds,
        "core_failures": core_failures,
        "mutation_failures": mutation_failures,
        "literal_M5_agreements": literal_m5_agreements,
        "literal_M5_agreements_all_saturated": all(
            next(
                bool(cell["saturated"])
                for cell in cells
                if (
                    f"{tuple(cell['pair'][0])}->{tuple(cell['pair'][1])}"
                    f"/s={cell['sign']}/b={cell['b']}/T={cell['T']}"
                )
                == label
            )
            for label in literal_m5_agreements
        ),
        "repaired_M5_failures": repaired_m5_failures,
        "poisson": {
            "eligible_unique_cells": n_poisson,
            "below_scale_cells": k_poisson,
            "fair_sign_upper_tail": frac_json(tail),
            "enemy_direction_signal": enemy_signal,
        },
        "law_survives": not core_failures,
        "mutations_have_teeth": not mutation_failures,
        "repaired_M5_has_teeth": not repaired_m5_failures,
    }


def depth_budget(depth_t: int) -> dict[str, object]:
    pair_losses: list[dict[str, object]] = []
    pairs = spine_pairs()
    for pair in pairs:
        pp = SPINE[pair.index - 2]
        c_prev = pair.kp - pp[1]
        loss = 3**c_prev * abs(pair.eprime)
        pair_losses.append(
            {
                "landing_into": pair.current,
                "eprime_abs": abs(pair.eprime),
                "three_exponent": c_prev,
                "loss": loss,
            }
        )
    two_steps: list[dict[str, object]] = []
    for left, right in zip(pair_losses, pair_losses[1:]):
        full_loss = int(left["loss"]) * int(right["loss"])
        mutant_loss = int(left["eprime_abs"]) * int(right["eprime_abs"])
        two_steps.append(
            {
                "path": [left["landing_into"], right["landing_into"]],
                "full_loss": full_loss,
                "mutant_drop_3_factors_loss": mutant_loss,
                "survives_at_T": depth_t > full_loss,
                "mutant_predicts_survival": depth_t > mutant_loss,
                "M6_overpredicts": depth_t > mutant_loss
                and not (depth_t > full_loss),
            }
        )
    first = two_steps[0]
    later = two_steps[1:]
    prediction_ok = bool(first["survives_at_T"]) and all(
        not bool(row["survives_at_T"]) for row in later
    )
    m6_bites = any(bool(row["M6_overpredicts"]) for row in later)
    return {
        "T": depth_t,
        "pair_losses": pair_losses,
        "two_step_paths": two_steps,
        "registered_first_double_step_only_survivor": prediction_ok,
        "M6_bites": m6_bites,
    }


def route_table() -> dict[str, object]:
    """Independent implementation of the old route's disclosed 18-row table."""
    rows: list[dict[str, object]] = []
    for idx in range(1, len(ROUTE_LADDER)):
        pair = Pair(idx, ROUTE_LADDER[idx - 1], ROUTE_LADDER[idx])
        for sigma in (1, -1):
            if pair.d == 1:
                rows.append(
                    {
                        "previous": pair.previous,
                        "current": pair.current,
                        "sign": sigma,
                        "T": 0,
                        "offset": 0,
                        "computed": 0,
                        "transported_minimum": 0,
                        "predicted": frac_json(Fraction(0)),
                        "ok": True,
                        "calibration": True,
                    }
                )
                continue
            width_end = min(128, pair.d.bit_length() - 1)
            ys: list[int] = []
            carries: list[int] = []
            ok = (1 << width_end) < pair.d
            for t in range(width_end + 1):
                y = (
                    sigma
                    * pow(2, t, pair.d)
                    * pow(pair.dp, -1, pair.d)
                ) % pair.d
                numerator = y * pair.dp - sigma * (1 << t)
                ok = ok and numerator % pair.e == 0
                ys.append(y)
                carries.append(numerator // pair.d)
            minimum = min(ys)
            transported = min(carries)
            common = sorted(
                {i for i, y in enumerate(ys) if y == minimum}
                & {i for i, s in enumerate(carries) if s == transported}
            )
            if not common:
                ok = False
                offset = min(i for i, y in enumerate(ys) if y == minimum)
            else:
                offset = common[0]
            predicted = Fraction(
                transported * pair.d + sigma * (1 << offset), pair.dp
            )
            ok = ok and predicted.denominator == 1 and predicted == minimum
            rows.append(
                {
                    "previous": pair.previous,
                    "current": pair.current,
                    "sign": sigma,
                    "T": width_end,
                    "offset": offset,
                    "computed": minimum,
                    "transported_minimum": transported,
                    "predicted": frac_json(predicted),
                    "ok": ok,
                    "calibration": False,
                }
            )
    tight = [
        row
        for row in rows
        if tuple(row["current"]) == (19, 12) and row["sign"] == -1
    ]
    return {
        "convention": {
            "ladder": ROUTE_LADDER,
            "window": "inclusive [0,T], T=min(128,floor(log2(D)))",
            "different_from_P2_spine": True,
        },
        "rows": rows,
        "row_count": len(rows),
        "all_ok": all(bool(row["ok"]) for row in rows),
        "tight_549_offset_4": len(tight) == 1
        and tight[0]["computed"] == 549
        and tight[0]["offset"] == 4,
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-offset", type=int, required=True)
    parser.add_argument("--random-arcs", type=int, required=True)
    parser.add_argument("--depth-budget-T", type=int, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    if args.random_arcs < 1 or args.random_arcs > 64:
        parser.error("--random-arcs must lie in [1,64]")
    if args.depth_budget_T != 1 << 16:
        parser.error("registered depth control requires --depth-budget-T 65536")

    p2 = run_p2(args.max_offset, args.random_arcs)
    budget = depth_budget(args.depth_budget_T)
    old_table = route_table()
    falsified = (
        not bool(p2["law_survives"])
        or not bool(p2["repaired_M5_has_teeth"])
    )
    result = {
        "probe": "E1 exact zero-loss one-step descent equivalence",
        "arithmetic": "integer/Fraction on every verdict path",
        "p2": p2,
        "depth_budget": budget,
        "old_route_18_row_independent_recomputation": old_table,
        "outcome": "falsified-as-probed" if falsified else "survived-probe",
        "limitations": [
            "Finite survival proves no asymptotic arc-repulsion bound.",
            "The old 18-row route table uses a different rung and window convention.",
            "Poisson coordinates are calibration, not a proof decision.",
        ],
    }
    args.output.write_text(json.dumps(result, indent=2) + "\n")

    print(f"law_survives={p2['law_survives']}")
    print(f"mutations_have_teeth={p2['mutations_have_teeth']}")
    print(f"repaired_M5_has_teeth={p2['repaired_M5_has_teeth']}")
    print(
        "literal_M5_agreements="
        f"{len(p2['literal_M5_agreements'])}; "
        "all_saturated="
        f"{p2['literal_M5_agreements_all_saturated']}"
    )
    print(f"poisson={p2['poisson']}")
    print(
        "depth_budget_first_only="
        f"{budget['registered_first_double_step_only_survivor']}; "
        f"M6_bites={budget['M6_bites']}"
    )
    print(
        "old_route_table="
        f"{old_table['row_count']}/18, all_ok={old_table['all_ok']}, "
        f"tight={old_table['tight_549_offset_4']}"
    )
    print(f"outcome={result['outcome']}")
    return 1 if falsified else 0


if __name__ == "__main__":
    raise SystemExit(main())
