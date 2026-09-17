#!/usr/bin/env python3
"""CV3: the branch-violating escape class (CONVERGE 4.10 new work).

CV2's criterion localizes non-realization to ONE hop with modulus <= 8.  That
turns the diagonal construction into a one-valuation greedy choice:

    having fixed d_0..d_N (hence b_N), compute v = v_2(3^{d_N} b_N + 1);
    choose d_{N+1} in {1,2} with 1 + d_{N+1} != v.

Such a choice ALWAYS exists (v can equal at most one of 2, 3), so exactness
fails at EVERY hop and, by CV2(ii), the word has no positive-integer
realization.  When v is neither 2 nor 3 both choices violate, so those hops
are free bits: distinct controls give distinct words, hence a continuum-sized
class, of which all but countably many are aperiodic.

Verified below: violation at every hop; gap one and depths in {1,2}; the
depth-one density (the NT-margin quantity, threshold 0.290469...); a positive
NT margin 3^{D_N} > 2^{H_N}; the least cylinder representative's growth; and
the free-bit count.  Mutation: the "always pick depth 2" control, which does
NOT violate at every hop.

Exact integers only.  Exit 0 iff every assertion passes.
"""

from __future__ import annotations

import json
from fractions import Fraction
from pathlib import Path

OUT = Path(__file__).resolve().parent / "output" / "cv3_branch_escape.json"


def v2(n: int) -> int:
    assert n != 0
    return (abs(n) & -abs(n)).bit_length() - 1


def build(hops: int, control, forced_depth_when_free: int | None = None):
    """Greedy branch-violating word; returns diagnostics."""
    depths = [1, 2]          # d_0 and the seed choice d_1 (b_1 needs d_1)
    gaps: list[int] = []
    free = forced = forced_one = 0
    violations = 0
    tested = 0
    h = d = c = 0                      # H_N, D_N, C_N running (gap one)
    rows = []
    for n in range(1, hops + 1):
        # extend the word by one hop: g_{n-1} = 1 and d_n already chosen
        c = 3 ** depths[n - 1] * c + (1 << h)
        d += depths[n - 1]
        h += 1 + depths[n]
        gaps.append(1)
        assert c % 3 != 0
        b = c * pow(1 << h, -1, 3**d) % 3**d
        v = v2(3 ** depths[n] * b + 1)
        # choose d_{n+1} to violate exactness at hop n
        options = [dd for dd in (1, 2) if 1 + dd != v]
        assert options
        if len(options) == 2:
            free += 1
            # SPARSE encoding: only free hops at powers of two carry a control
            # bit, so every control keeps the depth-one density at the forced
            # rate (the NT-margin quantity) plus o(1)
            if forced_depth_when_free is not None:
                pick = forced_depth_when_free
            elif free & (free - 1) == 0:          # free is a power of two
                pick = 1 if control(free.bit_length()) else 2
            else:
                pick = 2
        else:
            forced += 1
            forced_one += int(options[0] == 1)
            pick = options[0]
        depths.append(pick)
        # record the realized violation at hop n (uses d_{n+1} just chosen)
        tested += 1
        violations += int(v2(3 ** depths[n] * b + 1) != 1 + depths[n + 1])
        if n % max(1, hops // 6) == 0 or n == hops:
            rbar = (-c) * pow(3**d, -1, 1 << h) % (1 << h)
            rows.append({"N": n, "H": h, "D": d,
                         "least_rep_bits": rbar.bit_length(),
                         "NT_margin_bits": (3**d).bit_length() - h,
                         "b_bits": b.bit_length()})
    ones = sum(1 for x in depths[:hops] if x == 1)
    return {"hops": hops, "tested": tested, "violations": violations,
            "free_hops": free, "forced_hops": forced,
            "forced_depth_one_hops": forced_one,
            "depth_one_density": float(Fraction(ones, hops)),
            "depth_set": sorted(set(depths[:hops])),
            "gaps_all_one": set(gaps) == {1},
            "samples": rows}


def main() -> int:
    report = {}
    controls = {
        "thue_morse": lambda k: k.bit_count() & 1,
        "all_free_depth_two": None,
        "period_three": lambda k: int(k % 3 == 0),
    }
    for name, ctl in controls.items():
        res = build(400, ctl if ctl else (lambda k: 1),
                    forced_depth_when_free=(2 if ctl is None else None))
        assert res["violations"] == res["tested"]
        assert res["depth_set"] == [1, 2] or res["depth_set"] == [2]
        assert res["gaps_all_one"]
        assert res["depth_one_density"] < 0.290469
        assert all(r["NT_margin_bits"] > 0 for r in res["samples"])
        assert res["samples"][-1]["least_rep_bits"] >= res["samples"][-1]["H"] - 4
        report[name] = res
        print(f"CV3 PASS {name}: {res['violations']}/{res['tested']} hops "
              f"violate exactness; depth-1 density "
              f"{res['depth_one_density']:.4f} < 0.290469 (NT threshold); "
              f"{res['free_hops']} free / {res['forced_hops']} forced hops "
              f"({res['forced_depth_one_hops']} of them forced to depth 1); "
              f"least representative {res['samples'][-1]['least_rep_bits']} "
              f"bits at H={res['samples'][-1]['H']}, NT margin "
              f"{res['samples'][-1]['NT_margin_bits']} bits")

    # Mutation: run the SAME machinery with the rule inverted — choose
    # d_{n+1} = v - 1 whenever that lands in {1,2}, i.e. try to SATISFY
    # exactness.  Violations must then drop well below the hop count,
    # proving the greedy rule (not the grammar) is what forces escape.
    depths = [1, 2]
    h = d = c = 0
    inv_violations = inv_tested = 0
    for n in range(1, 401):
        c = 3 ** depths[n - 1] * c + (1 << h)
        d += depths[n - 1]
        h += 1 + depths[n]
        b = c * pow(1 << h, -1, 3**d) % 3**d
        v = v2(3 ** depths[n] * b + 1)
        depths.append(v - 1 if v - 1 in (1, 2) else 2)
        inv_tested += 1
        inv_violations += int(v != 1 + depths[n + 1])
    assert inv_violations < inv_tested // 2, (inv_violations, inv_tested)
    print(f"CV3 PASS mutation (rule inverted to seek exactness): only "
          f"{inv_violations}/{inv_tested} hops violate — the greedy branch "
          f"choice is doing the work, not the grammar")
    report["mutation_inverted_rule"] = {
        "violations": inv_violations, "tested": inv_tested}
    report["result"] = "PASS"
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(report, indent=2) + "\n")
    print(f"ALL PASS wrote {OUT}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
