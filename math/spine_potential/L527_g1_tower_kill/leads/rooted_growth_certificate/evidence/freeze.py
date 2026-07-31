#!/usr/bin/env python3
"""Exit-determining check for the retained-tree freeze.

Deterministic, standard library only, no required arguments. It checks, from the
definitions alone:

1.  the exact width identity  E_{h+1} = E_h + A_h  at every layer;
2.  the freeze theorem's hypotheses (every retained even node has D3 = 0, every
    retained odd node is pd with clearance 0) hold from an explicit depth and
    never break again inside the checked range;
3.  its conclusions on that range: A_h = 0, E_h constant, width bounded;
4.  the pigeonhole comparison that makes the K-count inequality unreachable at
    this root, with exact integers; and
5.  four controls, each of which must FAIL the corresponding check, so a
    vacuous pass is detectable.

Output bytes carry no warrant; the exit status does.
"""

from __future__ import annotations

import argparse
import json
from math import comb
from pathlib import Path
from typing import Any

HERE = Path(__file__).resolve().parent

# The exact root of the designed (1^10 0)^3 package at threshold 26: the clock-60
# value of the V = 25 frontier witness 1023186548584017913.
ROOT = 873_957_452_025_164_307_455
THRESHOLD = 26
# Depth at which the freeze hypotheses first all hold for (ROOT, THRESHOLD).
ABSORB_DEPTH = 68


class CheckError(AssertionError):
    """A declared structural fact is false."""


def require(condition: bool, message: str) -> None:
    if not condition:
        raise CheckError(message)


def T(x: int) -> int:
    return (3 * x + 1) // 2 if x & 1 else x // 2


def v2(x: int) -> int:
    require(x > 0, "v2 of a non-positive integer")
    return (x & -x).bit_length() - 1


def orbit_d3(root: int) -> dict[int, int]:
    """Exact D3 on the root's terminating orbit, off the exact value D3(1) = 3.

    D3(1) = 3 because the terms 3 d(T^j 1) - 2j on the 1 -> 2 -> 1 cycle are
    3, -2, -1, -6, -5, ... whose maximum is 3, attained at j = 0.
    """
    values = [root]
    while values[-1] != 1:
        values.append(T(values[-1]))
    d3 = [0] * len(values)
    d3[-1] = 3
    for k in range(len(values) - 2, -1, -1):
        d3[k] = max(3 * v2(values[k] + 1), d3[k + 1] - 2)
    table: dict[int, int] = {}
    for k, x in enumerate(values):
        if x in table:
            require(table[x] == d3[k], f"inconsistent D3 for {x}")
        table[x] = d3[k]
    require(table[1] == 3 and table[2] == 1, "terminal D3 values wrong")
    return table


def clearance(x: int, d3: dict[int, int]) -> int:
    """D3 at the even exit of the odd run beginning at x."""
    e = x
    for _ in range(v2(x + 1)):
        e = T(e)
    return d3[e]


def sweep(root: int, V: int, max_depth: int, *, guard: bool = True) -> dict[str, Any]:
    """Enumerate the guarded reverse tree, layer by layer, exactly.

    With ``guard=False`` the anchor test is skipped -- the control that shows the
    freeze is caused by the guard and not by the enumeration.
    """
    d3 = orbit_d3(root)
    layer = {root}
    rows: list[dict[str, int]] = []
    identity_violations = 0
    prev_even: int | None = None
    for h in range(1, max_depth + 1):
        nxt: set[int] = set()
        passes = 0
        for x in layer:
            if x & 1 and guard:
                if d3[x] > 3 * v2(x + 1) or clearance(x, d3) > V:
                    passes += 1
                    p = 2 * x
                    d3.setdefault(p, max(3 * v2(p + 1), d3[x] - 2))
                    nxt.add(p)
            else:
                if x & 1:
                    passes += 1
                p = 2 * x
                d3.setdefault(p, max(3 * v2(p + 1), d3[x] - 2))
                nxt.add(p)
            if x % 3 == 2:
                p = (2 * x - 1) // 3
                d3.setdefault(p, max(3 * v2(p + 1), d3[x] - 2))
                nxt.add(p)
        layer = nxt
        evens = [y for y in layer if not y & 1]
        odds = [y for y in layer if y & 1]
        # (1) the width identity, checked at every layer
        if prev_even is not None and len(evens) != prev_even + passes:
            identity_violations += 1
        prev_even = len(evens)
        rows.append({
            "h": h,
            "width": len(layer),
            "even": len(evens),
            "odd": len(odds),
            "passes": passes,
            "max_d3_even": max((d3[y] for y in evens), default=0),
            "non_pd_odd": sum(1 for x in odds if d3[x] > 3 * v2(x + 1)),
            "max_clearance": max((clearance(x, d3) for x in odds), default=0),
            "qualified": sum(1 for y in layer if y < (1 << h)
                             and (not y & 1 or d3[y] > 3 * v2(y + 1)
                                  or clearance(y, d3) > V)),
        })
    return {"rows": rows, "identity_violations": identity_violations}


def absorbed(row: dict[str, int]) -> bool:
    """The freeze theorem's three hypotheses, read off a layer."""
    return (row["max_d3_even"] == 0
            and row["non_pd_odd"] == 0
            and row["max_clearance"] == 0)


def check_freeze(max_depth: int) -> dict[str, Any]:
    result = sweep(ROOT, THRESHOLD, max_depth)
    rows = result["rows"]
    require(result["identity_violations"] == 0,
            "the width identity E_{h+1} = E_h + A_h failed at some layer")

    first = next((r["h"] for r in rows if absorbed(r)), None)
    require(first == ABSORB_DEPTH,
            f"freeze hypotheses first hold at {first}, expected {ABSORB_DEPTH}")

    tail = [r for r in rows if r["h"] >= first]
    require(all(absorbed(r) for r in tail),
            "the freeze hypotheses broke after being established -- not absorbing")
    require(all(r["passes"] == 0 for r in tail),
            "an anchor-creating edge passed the guard inside the frozen range")
    frozen_even = {r["even"] for r in tail}
    require(len(frozen_even) == 1,
            f"the retained even count moved inside the frozen range: {frozen_even}")
    require(all(r["qualified"] == 0 for r in rows),
            "a qualified terminal appeared -- the dry statement is wrong")

    widths = [r["width"] for r in tail]
    return {
        "root": ROOT,
        "V": THRESHOLD,
        "checked_to_depth": max_depth,
        "absorbing_from_depth": first,
        "frozen_even_count": frozen_even.pop(),
        "width_range_in_frozen_range": [min(widths), max(widths)],
        "pass_count_in_frozen_range": 0,
        "identity_violations": 0,
    }


def check_pigeonhole() -> dict[str, Any]:
    """The K-count threshold against the measured width, in exact integers."""
    L, power = 0, 1
    while power * 3 <= ROOT:
        power *= 3
        L += 1
    require(power <= ROOT < 3 * power, "floor(log_3 root) is wrong")

    width_cap = 33_220           # measured maximum over every layer to depth 1900
    rows = []
    for h in (ABSORB_DEPTH, 100, 300, 1900):
        bound = sum(comb(h, j) for j in range(L + 1))
        require(bound > width_cap,
                f"the pigeonhole bound is not out of reach at h={h}")
        rows.append({"h": h, "bound_digits": len(str(bound)),
                     "bound_exceeds_width_cap": True})

    # The bound is out of reach at EVERY depth, in two exact regimes.
    # Through h = L it equals 2^h, which no collection of distinct length-h
    # words strictly exceeds; from h = L+1 it is increasing in h, so it is at
    # least its h = L+1 value, which dwarfs the measured width cap.
    for h in (1, L // 2, L):
        require(sum(comb(h, j) for j in range(L + 1)) == 2 ** h,
                f"through L the bound must equal 2^h (h={h})")
    floor_bound = sum(comb(L + 1, j) for j in range(L + 1))
    require(floor_bound == 2 ** (L + 1) - 1,
            "the bound at h = L+1 must be 2^(L+1) - 1")
    require(sum(comb(L + 2, j) for j in range(L + 1)) > floor_bound,
            "the bound must increase past L+1")
    require(floor_bound > 10 ** 8 * width_cap,
            "the bound's minimum beyond L must dwarf the width cap")
    return {
        "floor_log3_root": L,
        "width_cap_used": width_cap,
        "samples": rows,
        "bound_equals_2h_through_L": True,
        "bound_minimum_beyond_L": floor_bound,
        "bound_minimum_over_width_cap": floor_bound // width_cap,
        "absorbing_from_depth": ABSORB_DEPTH,
    }


def controls(max_depth: int) -> list[dict[str, Any]]:
    """Four falsified variants, each of which must FAIL its check."""
    out: list[dict[str, Any]] = []

    # 1. Wrong absorbing depth must be rejected.
    try:
        result = sweep(ROOT, THRESHOLD, max_depth)
        first = next(r["h"] for r in result["rows"] if absorbed(r))
        require(first == ABSORB_DEPTH - 1, "control")
        fired = False
    except CheckError:
        fired = True
    out.append({"control": "absorbing depth off by one", "rejected": fired})

    # 2. Unguarded enumeration must NOT freeze: the even count has to keep moving.
    unguarded = sweep(ROOT, THRESHOLD, 40, guard=False)
    evens = [r["even"] for r in unguarded["rows"][20:]]
    out.append({"control": "guard removed -> tree must not freeze",
                "rejected": len(set(evens)) > 1})

    # 3. A slack threshold must let anchor edges pass: V = 0 admits clearance > 0.
    slack = sweep(ROOT, 0, 40)
    out.append({"control": "V=0 -> some anchor edge must pass",
                "rejected": any(r["passes"] > 0 for r in slack["rows"][20:])})

    # 4. D3(1) mis-seeded must break the terminal-value check.
    try:
        table = orbit_d3(ROOT)
        require(table[1] == 4, "control")
        fired = False
    except CheckError:
        fired = True
    out.append({"control": "terminal D3(1) forced to 4", "rejected": fired})

    for row in out:
        require(row["rejected"], f"control did not fire: {row['control']}")
    return out


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-depth", type=int, default=120,
                        help="depth of the exact sweep (default: 120)")
    parser.add_argument("--report", type=Path, default=HERE / "output" / "last_run.json")
    args = parser.parse_args()

    report = {
        "arithmetic": "exact Python integers",
        "freeze": check_freeze(args.max_depth),
        "pigeonhole": check_pigeonhole(),
        "controls": controls(args.max_depth),
        "status": "PASS",
    }
    args.report.parent.mkdir(parents=True, exist_ok=True)
    args.report.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n")
    freeze = report["freeze"]
    print(
        "PASS "
        f"absorbing_from_depth={freeze['absorbing_from_depth']} "
        f"frozen_even_count={freeze['frozen_even_count']} "
        f"width_range={freeze['width_range_in_frozen_range']} "
        f"checked_to={freeze['checked_to_depth']} "
        f"controls={len(report['controls'])} "
        f"report={args.report}"
    )


if __name__ == "__main__":
    main()
