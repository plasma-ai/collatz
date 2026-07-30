#!/usr/bin/env python3
"""Bounded exact-integer probe of the survey's burst--cooldown word w*.

Breadth mode checks the three-cycle central instance and all three requested
mutations.  Deep mode extends the genuine cylinder lift, performs a bounded
nu-digit census, and tests the proposed robustness grid.  This is evidence
about finite prefixes only; it cannot establish integrality or
non-integrality of the infinite 2-adic seed.
"""

from __future__ import annotations

import argparse
import json
from dataclasses import dataclass


def shortcut(x: int) -> int:
    return (3 * x + 1) // 2 if x & 1 else x // 2


def v2(x: int) -> int:
    return (x & -x).bit_length() - 1


def ceil_log2_pow3(d: int) -> int:
    p = 3**d
    return (p - 1).bit_length()


@dataclass(frozen=True)
class Anchor:
    rho: int
    d: int
    tag: str
    cycle: int


def build_word(
    cycles: int,
    entry: int = 20,
    gap: int = 29,
    schedule: str = "j+3",
    include_cooldown: bool = True,
) -> tuple[list[int], list[Anchor], list[tuple[int, int, str]]]:
    blocks: list[tuple[int, int, str]] = []
    for j in range(1, cycles + 1):
        if schedule == "j+3":
            length = j + 3
        elif schedule == "2j":
            length = 2 * j
        elif schedule == "j2":
            length = j * j
        else:
            raise ValueError(schedule)
        d = entry
        depths = [d]
        for _ in range(length):
            d = ceil_log2_pow3(d)
            depths.append(d)
        for i, dd in enumerate(depths):
            tag = "entry" if i == 0 else ("top" if i == length else "mid")
            blocks.append((dd, 1, f"c{j}:{tag}"))
        if include_cooldown:
            blocks.append((1, gap, f"c{j}:cool"))

    word: list[int] = []
    anchors: list[Anchor] = []
    rho = 0
    for d, g, tag in blocks:
        cycle = int(tag.split(":")[0][1:])
        anchors.append(Anchor(rho, d, tag, cycle))
        word.extend([1] * d)
        word.extend([0] * g)
        rho += d + g
    return word, anchors, blocks


def word_quantities(word: list[int], anchors: list[Anchor]) -> dict:
    scores = [3 * a.d - 2 * a.rho for a in anchors]
    decreasing = [scores[i] > scores[i + 1] for i in range(len(scores) - 1)]
    q = []
    for i, a in enumerate(anchors[:-1]):
        e = a.rho + a.d
        direct = max(
            3 * b.d - 2 * (b.rho - e) for b in anchors[i + 1 :]
        )
        q.append(max(0, direct))
    return {"scores": scores, "decreasing": decreasing, "q": q}


def cylinder_lift(word: list[int]) -> int:
    c = 0
    ones = 0
    for k, bit in enumerate(word):
        if bit:
            c = 3 * c + (1 << k)
            ones += 1
    modulus = 1 << len(word)
    r = (-c * pow(pow(3, ones, modulus), -1, modulus)) % modulus
    return modulus if r == 0 else r


def realizes_prefix(seed: int, word: list[int]) -> bool:
    x = seed
    for bit in word:
        if (x & 1) != bit:
            return False
        x = shortcut(x)
    return True


def terminated_orbit(seed: int, step_cap: int) -> list[int] | None:
    xs = [seed]
    for _ in range(step_cap):
        if xs[-1] == 1:
            return xs
        xs.append(shortcut(xs[-1]))
    return xs if xs[-1] == 1 else None


def exact_true_anchor_check(
    xs: list[int], anchors: list[Anchor], word_q: list[int], threshold: int
) -> dict:
    t = len(xs) - 1
    depths = [v2(x + 1) for x in xs]
    # Exact future D3 envelope after the first 1, using the 1,2 periodic tail.
    M = [0] * (t + 2)
    M[t], M[t + 1] = 3, 1
    for k in range(t - 1, -1, -1):
        M[k] = max(3 * depths[k], M[k + 1] - 2)

    pd_ok = 0
    pd_bad = 0
    dip_ok = 0
    dip_bad = 0
    episode_ok = 0
    episode_bad = 0
    crashes = []
    for i, a in enumerate(anchors[:-1]):
        if a.rho >= t or a.rho + a.d > t + 1:
            raise AssertionError("termination occurred inside designed prefix")
        true_pd = 3 * depths[a.rho] == M[a.rho]
        true_q = M[a.rho + a.d]
        if true_pd:
            pd_ok += 1
        else:
            pd_bad += 1
        if a.tag.endswith(":top") or a.tag.endswith(":cool"):
            if true_pd and true_q <= threshold:
                dip_ok += 1
            else:
                dip_bad += 1
        else:
            if true_pd and true_q > threshold and true_q >= word_q[i]:
                episode_ok += 1
            else:
                episode_bad += 1
        if a.tag.endswith(":top"):
            b = anchors[i + 1]
            m0 = (xs[a.rho] + 1) >> depths[a.rho]
            m1 = (xs[b.rho] + 1) >> depths[b.rho]
            crashes.append(m1 > m0)
    return {
        "pd_ok": pd_ok,
        "pd_bad": pd_bad,
        "dip_ok": dip_ok,
        "dip_bad": dip_bad,
        "episode_ok": episode_ok,
        "episode_bad": episode_bad,
        "crash_bank_rises": crashes,
    }


def delta_bit_floors(word: list[int]) -> list[int]:
    c = 0
    ones = 0
    out = []
    for k, bit in enumerate(word):
        if bit:
            c = 3 * c + (1 << k)
            ones += 1
        numerator = 3**ones + c
        out.append(numerator.bit_length() - 1 - (k + 1))
    return out


def longest_zero_run_lsb(seed: int, width: int) -> int:
    run = best = 0
    for k in range(width):
        if (seed >> k) & 1:
            run = 0
        else:
            run += 1
            best = max(best, run)
    return best


def ledger_mutation_count(anchors: list[Anchor], q: list[int]) -> tuple[int, int]:
    exact = 0
    coeff4_fires = 0
    start = 0
    cycles = max(a.cycle for a in anchors)
    for cycle in range(1, cycles + 1):
        idx = [i for i, a in enumerate(anchors) if a.cycle == cycle]
        burst = [i for i in idx if not anchors[i].tag.endswith(":cool")]
        if len(burst) < 2 or burst[-1] >= len(q):
            continue
        i0, i1 = burst[0], burst[-1]
        dd = [anchors[i].d for i in range(i0, i1 + 1)]
        rr = [anchors[i].rho for i in range(i0, i1 + 1)]
        lhs = sum(q[i0:i1])
        rhs5 = 5 * sum(dd) - 3 * dd[0] - 2 * dd[-1] - 2 * (rr[-1] - rr[0])
        rhs4 = 4 * sum(dd) - 3 * dd[0] - 2 * dd[-1] - 2 * (rr[-1] - rr[0])
        exact += int(lhs == rhs5)
        coeff4_fires += int(lhs != rhs4)
        start = i1
    return exact, coeff4_fires


def central_check(cycles: int, step_cap: int, threshold: int) -> dict:
    word, anchors, _ = build_word(cycles)
    wq = word_quantities(word, anchors)
    lift = cylinder_lift(word)
    orbit = terminated_orbit(lift, step_cap)
    out = {
        "cycles": cycles,
        "letters": len(word),
        "anchors": len(anchors),
        "all_anchor_scores_strictly_decrease": all(wq["decreasing"]),
        "prefix_realized": realizes_prefix(lift, word),
        "lift_bits": lift.bit_length(),
        "lift_ones": lift.bit_count(),
        "terminated_within_step_cap": orbit is not None,
        "step_cap": step_cap,
    }
    exact, mutated = ledger_mutation_count(anchors, wq["q"])
    out["ledger_cycles_exact"] = exact
    out["coeff5_to4_mutation_fires"] = mutated
    if orbit is not None:
        out["termination_steps"] = len(orbit) - 1
        out["true_anchor_check"] = exact_true_anchor_check(
            orbit, anchors, wq["q"], threshold
        )
    floors = delta_bit_floors(word)
    # Locate the start of the last cycle.
    last_start = next(a.rho for a in anchors if a.cycle == cycles)
    out["delta_floor_at_end"] = floors[-1]
    out["delta_floor_min_last_cycle"] = min(floors[last_start:])
    return out


def mutation_checks() -> dict:
    # (a) Gap 29 -> 27: cooldown-to-next-entry score rises by one.
    _, a27, _ = build_word(2, gap=27)
    q27 = word_quantities([], a27)
    cool_idx = next(i for i, a in enumerate(a27) if a.tag == "c1:cool")
    delta_score_27 = q27["scores"][cool_idx + 1] - q27["scores"][cool_idx]

    # (c) Delete cooldown: the preceding top sees the next entry immediately.
    word_nc, a_nc, _ = build_word(2, include_cooldown=False)
    q_nc = word_quantities(word_nc, a_nc)
    top_idx = next(i for i, a in enumerate(a_nc) if a.tag == "c1:top")
    top_q_no_cool = q_nc["q"][top_idx]

    return {
        "gap27_next_minus_cool_score": delta_score_27,
        "gap27_cooldown_loses_pd": delta_score_27 > 0,
        "delete_cooldown_previous_top_Q": top_q_no_cool,
        "delete_cooldown_kills_Q_le_2_dip": top_q_no_cool > 2,
    }


def robustness_grid() -> list[dict]:
    rows = []
    for entry in (20, 50, 100):
        for gap in (29, 31, 41):
            for schedule in ("j+3", "2j", "j2"):
                _, anchors, _ = build_word(
                    3, entry=entry, gap=gap, schedule=schedule
                )
                wq = word_quantities([], anchors)
                bad = [
                    i
                    for i, ok in enumerate(wq["decreasing"])
                    if not ok
                ]
                rows.append(
                    {
                        "entry": entry,
                        "gap": gap,
                        "schedule": schedule,
                        "all_scores_decrease": not bad,
                        "first_bad_hop": bad[0] if bad else None,
                        "necessary_gap_floor": (3 * entry - 5) // 2 + 1,
                    }
                )
    return rows


def digit_census(target: int) -> dict:
    cycles = 1
    while True:
        word, _, _ = build_word(cycles)
        if len(word) >= target:
            break
        cycles += 1
    word = word[:target]
    r = cylinder_lift(word)
    return {
        "target_letters": target,
        "cycles_needed_before_truncation": cycles,
        "ones": r.bit_count(),
        "ones_density_over_N": r.bit_count() / target,
        "bit_length": r.bit_length(),
        "longest_zero_run_in_N_digits": longest_zero_run_lsb(r, target),
        "prefix_realized": realizes_prefix(r, word),
    }


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--mode", choices=("breadth", "deep"), required=True)
    ap.add_argument("--cycles", type=int, default=6)
    ap.add_argument("--step-cap", type=int, default=3_000_000)
    ap.add_argument("--digit-limit", type=int, default=20_000)
    ap.add_argument("--threshold", type=int, default=50)
    args = ap.parse_args()

    if args.mode == "breadth":
        out = {
            "mode": args.mode,
            "central": central_check(3, args.step_cap, args.threshold),
            "mutations": mutation_checks(),
        }
    else:
        out = {
            "mode": args.mode,
            "extension": central_check(args.cycles, args.step_cap, args.threshold),
            "digits": digit_census(args.digit_limit),
            "robustness_grid": robustness_grid(),
        }
    print(json.dumps(out, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
