#!/usr/bin/env python3
"""Structurally disjoint exact verifier for L593.

The author's probe follows shortcut-T one step at a time from a dense seed
interval and builds suffix-max arrays. This verifier instead (i) exhausts
finite anchor depth/gap words and finds maxima by pairwise comparison, and
(ii) advances actual orbits one whole anchor block at a time. All
verdict-bearing arithmetic is integral and every cap is a command-line input.
"""

from __future__ import annotations

import argparse
import itertools
from dataclasses import dataclass


BOUNDARY_N = (50, 100, 500)
BOUNDARY_OFFSETS = (1, 3, 5)


def v2(n: int) -> int:
    if n == 0:
        raise ValueError("v2(0)")
    n = abs(n)
    return (n & -n).bit_length() - 1


@dataclass(frozen=True)
class Anchor:
    rho: int
    x: int
    d: int
    m: int

    @property
    def e(self) -> int:
        return self.rho + self.d


def direct_hop(a: Anchor) -> tuple[Anchor, int]:
    """Advance one whole anchor block without iterating shortcut-T."""

    z = 3**a.d * a.m - 1
    g = v2(z)
    x_next = z >> g
    d_next = v2(x_next + 1)
    m_next = (x_next + 1) >> d_next
    nxt = Anchor(a.e + g, x_next, d_next, m_next)
    if a.x != 2**a.d * a.m - 1:
        raise AssertionError("source coordinate")
    if 2 ** (g + d_next) * m_next != 3**a.d * a.m + (2**g - 1):
        raise AssertionError("hop ledger")
    if v2(3**a.d * a.m - 1) != g:
        raise AssertionError("gap valuation")
    return nxt, g


def direct_stream(seed: int, hop_cap: int, tail_hops: int = 8) -> list[Anchor]:
    """Generate anchors directly and fail loudly if convergence hits the cap."""

    if seed <= 0 or not seed & 1:
        raise ValueError("direct-stream seed must be positive odd")
    d = v2(seed + 1)
    out = [Anchor(0, seed, d, (seed + 1) >> d)]
    hit_one = seed == 1
    remaining_tail = tail_hops if hit_one else None
    for _ in range(hop_cap):
        nxt, _ = direct_hop(out[-1])
        out.append(nxt)
        if nxt.x == 1:
            if not hit_one:
                hit_one = True
                remaining_tail = tail_hops
            else:
                assert remaining_tail is not None
                remaining_tail -= 1
                if remaining_tail == 0:
                    return out
    raise RuntimeError(
        f"direct anchor cap exhausted: seed={seed}, cap={hop_cap},"
        f" hit_one={hit_one}"
    )


def finite_data(
    depths: tuple[int, ...], gaps: tuple[int, ...]
) -> tuple[list[int], list[int], list[int], list[int], list[int | None]]:
    """Compute finite record data by pairwise comparisons, not suffix scan."""

    length = len(depths)
    if len(gaps) != length - 1:
        raise ValueError("gap count")
    rho = [0]
    for i, g in enumerate(gaps):
        rho.append(rho[-1] + depths[i] + g)
    scores = [3 * depths[i] - 2 * rho[i] for i in range(length)]
    pd = [
        i
        for i in range(length)
        if all(scores[i] >= scores[h] for h in range(i + 1, length))
    ]
    q = [0] * length
    first: list[int | None] = [None] * length
    for i in range(length - 1):
        future_max = max(scores[h] for h in range(i + 1, length))
        j = next(h for h in range(i + 1, length) if scores[h] == future_max)
        first[i] = j
        q[i] = max(0, future_max + 2 * (rho[i] + depths[i]))
    return rho, scores, pd, q, first


def check_word(
    depths: tuple[int, ...], gaps: tuple[int, ...], mutate: str | None
) -> tuple[bool, str | None, dict[str, int]]:
    rho, scores, pd, q, first = finite_data(depths, gaps)
    counts = {"q_zero": 0, "ties": 0, "positive_ledgers": 0}

    for i in range(len(depths) - 1):
        assert first[i] is not None
        j_first = int(first[i])
        future_max = scores[j_first]
        if mutate == "latest_attainer":
            j = max(
                h
                for h in range(i + 1, len(depths))
                if scores[h] == future_max
            )
        else:
            j = j_first
        next_pd = min(h for h in pd if h > i)
        if j != next_pd:
            return False, (
                f"attainer word d={depths},g={gaps},i={i}:"
                f" chosen={j},first_pd={next_pd}"
            ), counts
        raw = 3 * depths[j] - 2 * (rho[j] - rho[i] - depths[i])
        predicted = raw if mutate == "drop_clip" else max(0, raw)
        if predicted != q[i]:
            return False, (
                f"clip word d={depths},g={gaps},i={i}:"
                f" raw={raw},Q={q[i]}"
            ), counts
        theta = 2 * depths[i] + 3 * depths[j] - 2 * (rho[j] - rho[i])
        if max(0, theta) != q[i]:
            return False, f"nearest-neighbour d={depths},g={gaps},i={i}", counts
        if q[i] == 0:
            counts["q_zero"] += 1

        reset = 3 * depths[i + 1] - 2 * gaps[i]
        carry = q[i + 1] - 2 * (depths[i + 1] + gaps[i])
        if q[i] != max(0, reset, carry):
            return False, f"max recursion d={depths},g={gaps},i={i}", counts
        if reset == carry == q[i]:
            counts["ties"] += 1

        if q[i] > 0 or mutate == "drop_q_guard":
            h = j_first - 1
            lhs = 3 * depths[j_first] - 2 * gaps[h]
            rhs = q[i] + 2 * (
                (rho[h] + depths[h]) - (rho[i] + depths[i])
            )
            if lhs != rhs:
                return False, (
                    f"terminal word d={depths},g={gaps},i={i}:"
                    f" Q={q[i]},lhs={lhs},rhs={rhs}"
                ), counts

    # Every positive sub-stretch of consecutive pd anchors.
    for left in range(len(pd) - 1):
        for right in range(left + 1, len(pd)):
            ids = pd[left : right + 1]
            if not all(q[i] > 0 for i in ids[:-1]):
                continue
            lhs = sum(q[i] for i in ids[:-1])
            coeff = 4 if mutate == "ledger_5_to_4" else 5
            rhs = (
                coeff * sum(depths[i] for i in ids)
                - 3 * depths[ids[0]]
                - 2 * depths[ids[-1]]
                - 2 * (rho[ids[-1]] - rho[ids[0]])
            )
            if lhs != rhs:
                return False, (
                    f"ledger word d={depths},g={gaps},ids={tuple(ids)}:"
                    f" lhs={lhs},rhs={rhs}"
                ), counts
            counts["positive_ledgers"] += 1
    return True, None, counts


def exhaustive_words(
    depth_cap: int, gap_cap: int, length: int, mutate: str | None
) -> tuple[bool, str | None, dict[str, int]]:
    totals = {"words": 0, "q_zero": 0, "ties": 0, "positive_ledgers": 0}
    for depths in itertools.product(range(1, depth_cap + 1), repeat=length):
        for gaps in itertools.product(range(1, gap_cap + 1), repeat=length - 1):
            ok, failure, counts = check_word(depths, gaps, mutate)
            totals["words"] += 1
            for key in ("q_zero", "ties", "positive_ledgers"):
                totals[key] += counts[key]
            if not ok:
                return False, failure, totals
    return True, None, totals


def repair_seed_check(hop_cap: int, mutate: str | None) -> tuple[bool, str]:
    anchors = direct_stream(27, hop_cap)
    depths = tuple(a.d for a in anchors)
    gaps = tuple(anchors[i + 1].rho - anchors[i].e for i in range(len(anchors) - 1))
    rho, _, _, q, _ = finite_data(depths, gaps)
    i = rho.index(18)
    reset = 3 * depths[i + 1] - 2 * gaps[i]
    carry = q[i + 1] - 2 * (depths[i + 1] + gaps[i])
    tie = q[i] == reset == carry == 1
    if mutate == "exclusive_tie":
        tie = False
    if not tie:
        return False, (
            f"seed=27,rho=18:Q={q[i]},reset={reset},carry={carry},"
            f" reset_tie_priority={tie}"
        )

    anchors3 = direct_stream(3, hop_cap)
    d3 = tuple(a.d for a in anchors3)
    g3 = tuple(
        anchors3[k + 1].rho - anchors3[k].e
        for k in range(len(anchors3) - 1)
    )
    rho3, _, pd3, q3, first3 = finite_data(d3, g3)
    j = int(first3[0])
    raw = 3 * d3[j] - 2 * (rho3[j] - d3[0])
    clip_repair = q3[0] == 0 and raw == -3 and j == min(k for k in pd3 if k > 0)
    if not clip_repair:
        return False, (
            f"seed=3,rho=0:Q={q3[0]},raw={raw},first_pd={j},"
            f" clip_repair={clip_repair}"
        )
    return True, (
        "seed=27,rho=18:Q=reset=carry=1;"
        " seed=3,rho=0:Q=0,raw_margin=-3,next_anchor_pd"
    )


def boundary_hops(hop_count: int, mutate: str | None) -> tuple[bool, str]:
    checked = 0
    for n in BOUNDARY_N:
        for offset in BOUNDARY_OFFSETS:
            x = 2**n - offset
            d = v2(x + 1)
            a = Anchor(0, x, d, (x + 1) >> d)
            for hop_index in range(hop_count):
                source = a
                a, g = direct_hop(a)
                lhs = 2 ** (g + a.d) * a.m
                carry = 0 if mutate == "drop_boundary_carry" else 2**g - 1
                if lhs != 3**source.d * source.m + carry:
                    return False, (
                        f"N={n},offset={offset},hop={hop_index}:"
                        f" actual_carry={2**g-1},claimed_carry={carry}"
                    )
                checked += 1
    return True, (
        f"standing_boundary_hops={checked},"
        f" N={BOUNDARY_N},offsets={BOUNDARY_OFFSETS},per_input={hop_count}"
    )


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--depth-cap", type=int, default=5)
    parser.add_argument("--gap-cap", type=int, default=4)
    parser.add_argument("--word-length", type=int, default=4)
    parser.add_argument("--hop-cap", type=int, default=400)
    parser.add_argument("--boundary-hops", type=int, default=16)
    parser.add_argument(
        "--mutate",
        choices=(
            "drop_clip",
            "latest_attainer",
            "ledger_5_to_4",
            "drop_q_guard",
            "exclusive_tie",
            "drop_boundary_carry",
        ),
        default=None,
    )
    args = parser.parse_args()
    if min(
        args.depth_cap,
        args.gap_cap,
        args.word_length - 1,
        args.hop_cap,
        args.boundary_hops,
    ) < 1:
        raise ValueError("all caps must be positive and word length at least 2")

    ok_words, failure, totals = exhaustive_words(
        args.depth_cap, args.gap_cap, args.word_length, args.mutate
    )
    print(
        "PASS" if ok_words else "FAIL",
        "exhaustive_pairwise_record_words",
        " ".join(f"{k}={v}" for k, v in totals.items()),
    )

    repair_ok, repair_detail = repair_seed_check(args.hop_cap, args.mutate)
    print("PASS" if repair_ok else "FAIL", "two_repairs", repair_detail)
    if not repair_ok and failure is None:
        failure = repair_detail

    boundary_ok, boundary_detail = boundary_hops(args.boundary_hops, args.mutate)
    print("PASS" if boundary_ok else "FAIL", "boundary_direct_hops", boundary_detail)
    if not boundary_ok and failure is None:
        failure = boundary_detail

    print(
        "work:",
        f"depth_box=1..{args.depth_cap}",
        f"gap_box=1..{args.gap_cap}",
        f"word_length={args.word_length}",
        f"hop_cap={args.hop_cap}",
        "arithmetic=integers",
        "route=pairwise-record/direct-anchor-block",
    )
    if failure is not None:
        print("RESULT RED first_failing_input:", failure)
        return 1
    print("RESULT GREEN all financing identities and repair witnesses passed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
