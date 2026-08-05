#!/usr/bin/env python3
"""The deep all-odd bar classes at the corner window.

Facts used, all in-tree:
  * the corner window for a cycle minimum n is (T, X*] with t_0 = floor(T)
    (L619's statement; L370(3)/L230 constants), so n in [t_0+1, X*];
  * L575(i): s_1 = v_2(n+1) for the min-rotation word of n's own orbit.

Observation: the window is a strict sub-octave,
2^73 < t_0 < X* < 2^74, so for large v the set

    W_v = { n in [t_0+1, X*] : v_2(n+1) = v }
        = { u 2^v - 1 : u odd, u 2^v in [t_0+2, X*+1] }

is tiny: |W_73| = 0, |W_72| = 1, |W_71| = 2, ... .  Hence the all-odd bar class
of depth h, intersected with the window, is the FINITE set
union_{v >= h} W_v, and it is empty for h >= 73.  This script clears the deep
part of that union integer by integer with the unconditionally sound
cycle-minimum test

    if T^j(n) < n for some j >= 1 then n is not the minimum of any T-cycle,

using the exact jump T^v(n) = 3^v u - 1 for n + 1 = u 2^v (u odd) to skip the
all-odd run.  Every class depth h whose whole union is cleared is DEAD: no
member of the corner window in that class is a corner-cell cycle minimum.

Output: out/allodd_deep_census.json, written after every depth so a kill leaves
a truthful partial record.
"""

from __future__ import annotations

import json
import pathlib
import sys
import time

T0 = 11235001691093021257301
XSTAR = 17233559145553948757361

V_MAX = 74
V_MIN = int(sys.argv[1]) if len(sys.argv) > 1 else 50
STEP_CAP = 4000  # T-steps allowed after the all-odd run before flagging

OUT = pathlib.Path(__file__).with_name("output") / "allodd_deep_census.json"
OUT.parent.mkdir(parents=True, exist_ok=True)


def t_iterate_until_below(start: int, floor_value: int, cap: int) -> int:
    """Steps until the T-orbit of start drops below floor_value; -1 if capped."""
    x = start
    for j in range(1, cap + 1):
        x = (3 * x + 1) >> 1 if x & 1 else x >> 1
        if x < floor_value:
            return j
    return -1


# Self-check of the all-odd jump identity against direct T-iteration.
def t_steps(x: int, k: int) -> int:
    for _ in range(k):
        x = (3 * x + 1) >> 1 if x & 1 else x >> 1
    return x


jump_ok = True
for v in range(1, 40):
    for u in (1, 3, 5, 7, 9, 11, 13, 15, 17, 4097):
        n = u * (1 << v) - 1
        jump_ok &= t_steps(n, v) == 3**v * u - 1
        # and the run really is all-odd of length exactly v
        x = n
        for _ in range(v):
            jump_ok &= x & 1 == 1
            x = (3 * x + 1) >> 1
        jump_ok &= x % 2 == 0
assert jump_ok, "all-odd jump identity failed"
print("PASS  all-odd jump identity T^v(u 2^v - 1) = 3^v u - 1 (390 fixtures)")

report: dict[str, object] = {
    "window": [T0 + 1, XSTAR],
    "step_cap": STEP_CAP,
    "jump_identity_checked": True,
    "depths": [],
    "dead_depths": [],
    "survivors": [],
}

rows: list[dict[str, object]] = []
start_wall = time.time()
total_tested = 0
max_steps_seen = 0
survivors: list[dict[str, object]] = []

for v in range(V_MAX, V_MIN - 1, -1):
    lo_u = -(-(T0 + 2) // (1 << v))  # ceil
    hi_u = (XSTAR + 1) // (1 << v)
    tested = 0
    killed = 0
    local_max = 0
    for u in range(lo_u | 1, hi_u + 1, 2):  # odd u only: v_2(n+1) exactly v
        n = u * (1 << v) - 1
        if n < T0 + 1 or n > XSTAR:
            continue
        tested += 1
        j = t_iterate_until_below(3**v * u - 1, n, STEP_CAP)
        if j < 0:
            survivors.append({"v": v, "u": u, "n": n})
        else:
            killed += 1
            local_max = max(local_max, j)
    total_tested += tested
    max_steps_seen = max(max_steps_seen, local_max)
    row = {
        "v": v,
        "class_size_exact_v": tested,
        "killed_by_descent": killed,
        "max_descent_steps": local_max,
        "elapsed_s": round(time.time() - start_wall, 1),
    }
    rows.append(row)
    report["depths"] = rows
    # class depth h is dead once every v >= h has been cleared; rows are
    # processed strictly downward, so the whole processed range is dead iff no
    # survivor has appeared yet.
    report["dead_depths"] = [] if survivors else [r["v"] for r in rows]
    report["survivors"] = survivors
    report["total_tested"] = total_tested
    report["max_descent_steps_overall"] = max_steps_seen
    OUT.write_text(json.dumps(report, indent=2) + "\n")
    print(
        f"v={v}: {tested} window integers with v_2(n+1)=v, "
        f"{killed} killed by descent, max steps {local_max}, "
        f"{row['elapsed_s']}s cumulative",
        flush=True,
    )

all_clear = not survivors
print()
print(f"total window integers tested: {total_tested}")
print(f"survivors (no descent within {STEP_CAP} steps): {len(survivors)}")
print(
    f"VERDICT: all-odd bar classes h = {V_MIN}..73 are "
    f"{'DEAD (every member descends)' if all_clear else 'NOT fully cleared'}"
)
sys.exit(0 if all_clear else 1)
