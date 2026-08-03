#!/usr/bin/env python3
"""Exact domain audit for 104.2's zero-gain red fixture.

The T4 construction supplies a *local* PT state (D,b) and a finite future
depth-2 path.  DICT's nu, by contrast, is the fixed-origin 2-adic seed of a
whole parity word.  This script regrows the n=8 and n=64 T4 states from the
filed congruence and checks that no nu is specified by those data.

It also checks the only canonical completion one might accidentally substitute:
the fixed-origin infinite word (110)^infinity has nu=-5 and b=3^D-1 at every
matching conductor.  Those b's are even and are not the odd T4 states.  Thus
that completion is a different object, not the red fixture's missing seed.

Usage:
    python3 red_fixture_domain.py
    python3 red_fixture_domain.py --output /tmp/report.json
"""

from __future__ import annotations

import argparse
import json
from functools import lru_cache
from pathlib import Path


def v2(n: int) -> int:
    if n == 0:
        return 10**9
    n = abs(n)
    return (n & -n).bit_length() - 1


def pt_child(d: int, D: int, b: int, d_next: int) -> tuple[int, int]:
    e = 1 + d_next
    Pn = 3 ** (D + d)
    A = 3**d * b + 1
    j = (-A * pow(Pn, -1, 1 << e)) % (1 << e)
    num = A + j * Pn
    assert num % (1 << e) == 0
    return num >> e, j


def t4_target(n: int) -> dict[str, object]:
    s = n + 2
    K = 3 * s + 1
    q = lambda r: (8**r - 1) // 7
    D = 1
    while 3**D <= 1 << K:
        D += 1
    b0 = (-1 - 2 * 3**D * q(s)) % (1 << K)
    assert 0 < b0 < 3**D and b0 & 1
    b, Dc = b0, D
    rows = []
    for i in range(n):
        modulus_exp = K - 3 * i
        rhs = (-1 - 2 * 3 ** (D + 2 * i) * q(s - i)) % (1 << modulus_exp)
        assert b % (1 << modulus_exp) == rhs
        child, j = pt_child(2, Dc, b, 2)
        assert v2(b + 1) == 1
        assert j == 2 and child & 1
        rows.append({
            "i": i,
            "D": Dc,
            "b_mod_16": b % 16,
            "phi": v2(b + 1),
            "psi": v2(b - 1),
            "j": j,
        })
        b, Dc = child, Dc + 2
    return {
        "n": n,
        "D": D,
        "K": K,
        "b0": b0,
        "b0_mod_16": b0 % 16,
        "all_local_b_odd": True,
        "all_phi_one": all(r["phi"] == 1 for r in rows),
        "all_j_two": all(r["j"] == 2 for r in rows),
        "twin_capitals": sorted({r["psi"] for r in rows}),
        "rows": rows,
    }


def band_state(depths: tuple[int, ...], current_depth: int) -> dict[str, int]:
    """Fixed-origin GAP-B state after every depth in ``depths`` is consumed."""
    D = H = C = 0
    all_depths = depths + (current_depth,)
    for i, d in enumerate(depths):
        C = 3**d * C + (1 << H)
        D += d
        H += 1 + all_depths[i + 1]
    P = 3**D
    b = C * pow(1 << H, -1, P) % P
    return {"D": D, "H": H, "C": C, "b": b}


def full_seed_residue(depths: tuple[int, ...], current_depth: int) -> dict[str, int]:
    """Least seed for the shortcut prefix through the current odd run."""
    D = L = c = 0
    for d in depths:
        c = 3**d * c + (1 << L) * (3**d - 2**d)
        D += d
        L += d + 1
    modulus_exp = L + current_depth
    modulus = 1 << modulus_exp
    R = (-(c + (1 << L)) * pow(3**D, -1, modulus)) % modulus
    assert R != 0
    return {"clock": modulus_exp, "residue": R}


@lru_cache(maxsize=None)
def compositions(total: int) -> tuple[tuple[int, ...], ...]:
    if total == 0:
        return ((),)
    out = []
    for d in (1, 2):
        if d <= total:
            out.extend((d,) + tail for tail in compositions(total - d))
    return tuple(out)


def origin_reachability_at_D20(target_b: int) -> dict[str, int | bool]:
    """Exhaust the entire {1,2}-composition set at the n=8 conductor."""
    words = compositions(20)
    hits = 0
    for prefix in words:
        if band_state(prefix, 2)["b"] == target_b:
            hits += 1
    assert len(words) == 10946
    assert hits == 0
    return {"compositions": len(words), "hits": hits, "exhaustive": True}


def constant_two_control(D: int, target_b: int) -> dict[str, object]:
    assert D % 2 == 0
    blocks = D // 2
    st = band_state((2,) * blocks, 2)
    P = 3**D
    assert st["b"] == P - 1
    assert st["b"] % 2 == 0
    assert st["b"] != target_b

    # One 110 block acts by x |-> (9x+5)/8.  Its unique periodic 2-adic
    # fixed point is therefore nu=-5.
    nu = -5
    assert 8 * nu == 9 * nu + 5
    gap_position = 3 * blocks + 2
    modulus = 1 << (gap_position + 1)
    nu_residue = nu % modulus
    gap_bit = (nu_residue >> gap_position) & 1
    odd_window = (nu_residue >> (3 * blocks)) & 0b11
    assert gap_bit == 1 and odd_window == 3
    return {
        "interpretation": "fixed-origin (110)^infinity control, not T4",
        "nu": nu,
        "blocks_before_state": blocks,
        "b": st["b"],
        "b_formula": "3^D-1",
        "b_even": True,
        "target_b_equal": False,
        "odd_run_window_t": odd_window,
        "following_gap_digit_s": gap_bit,
        "support_verdict": "t-visible and gap-visible at this window",
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--output", type=Path,
        default=Path(__file__).with_name("red_fixture_domain_output.json"),
    )
    args = parser.parse_args()

    cases = [t4_target(8), t4_target(64)]
    assert [c["D"] for c in cases] == [20, 126]
    assert [c["K"] for c in cases] == [31, 199]

    # D alone cannot determine nu: two fixed-origin prefixes with the same
    # total D have distinct seed residues and distinct current representatives.
    ambiguity = []
    for D in (20, 126):
        a = (2,) * (D // 2)
        z = (1,) * D
        sa, sz = band_state(a, 2), band_state(z, 2)
        ra, rz = full_seed_residue(a, 2), full_seed_residue(z, 2)
        assert (sa["b"], ra["residue"]) != (sz["b"], rz["residue"])
        ambiguity.append({
            "D": D,
            "prefix_A": "all depth 2",
            "prefix_B": "all depth 1",
            "A_H": sa["H"],
            "B_H": sz["H"],
            "A_b": sa["b"],
            "B_b": sz["b"],
            "A_seed_residue": ra["residue"],
            "B_seed_residue": rz["residue"],
            "same_D_but_distinct_fixed_origin_data": True,
        })

    controls = [constant_two_control(c["D"], c["b0"]) for c in cases]
    reach20 = origin_reachability_at_D20(cases[0]["b0"])

    report = {
        "result": "PASS",
        "verdict": "NO-SEED / DOMAIN-DECOUPLED",
        "reason": (
            "T4 specifies only local PT data (D,b) and a finite future. "
            "DICT nu requires a fixed-origin whole parity word; no prefix, "
            "H, C, or completion is supplied.  Therefore t-window support "
            "is undefined for the red fixture itself."
        ),
        "cases": cases,
        "same_D_ambiguity": ambiguity,
        "constant_two_controls": controls,
        "D20_origin_reachability": reach20,
        "consequence": (
            "The local zero-gain family cannot red-test a fixed-origin seed "
            "coordinate unless an origin/reachability certificate is added. "
            "Substituting nu=-5 changes b to the even state 3^D-1."
        ),
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, indent=2) + "\n")
    print(
        "RED FIXTURE DOMAIN PASS: n=8/64 regrown at D=20/126; "
        "no fixed-origin nu is specified; (110)^infinity control nu=-5 "
        "has b=3^D-1 != target; D=20 reachability 0/10946"
    )
    print(f"wrote {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
