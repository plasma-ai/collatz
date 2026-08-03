#!/usr/bin/env python3
"""CONVERGE 167.1 — the switch renewal law in closed form, and its census.

CSD closes the normalized echo coordinates, so link 6 has to be attacked in the
valuation chain.  There the sign spend happens ONLY at run switches (within a
run the law w_d -> 3^d w_d / 2^{d+1} is multiplicative, hence sign-free), so the
live object is the renewal of v2 at a switch.  This driver derives and checks
that renewal in closed form and censuses it on real germs.

Exact laws checked (each an immediate corollary of the filed UNIFIED RUN LAW
plus w_3 = 11 w_2 + 36; no novelty claimed for the inputs):

  R23   at the terminal state of a maximal depth-2 run, v2(w_2) = 2, so
        w_2 = 4 mu with mu odd, and
              v2(w_3) = 2 + v2(11 mu + 9).
        The switch is survived (next depth exactly 3) iff v2(11 mu + 9) >= 2,
        i.e. iff mu = 1 (mod 4).  The depth-3 run length is then
              s = floor( (2 + v2(11 mu + 9)) / 4 ).
  R32   at the terminal state of a maximal depth-3 run, v2(w_3) = 2, so
        w_3 = 4 nu with nu odd, 11 | nu - 9, and
              v2(w_2) = 2 + v2(nu - 9).
        The next depth-2 run length is r = floor(v2(w_2)/3).
  CONT  continuing PAST the next run needs, by the filed run-exit law,
        v2(w_3) = 2 (mod 4) resp. v2(w_2) = 2 (mod 3), i.e.
        v2(11 mu + 9) = 0 (mod 4) resp. v2(nu - 9) = 0 (mod 3).

The census then measures how often real germs pass each gate.  Densities are
COMPUTATIONAL EVIDENCE and the geometric model behind them is a HEURISTIC: the
successive valuations are not proved independent.

Exit 0 iff every exact check passes.
"""

from __future__ import annotations

import json
import sys
from collections import Counter
from fractions import Fraction
from pathlib import Path

CHECKS = 0
FAILURES: list[str] = []


def check(cond: bool, msg: str) -> None:
    global CHECKS
    CHECKS += 1
    if not cond:
        FAILURES.append(msg)


def v2(n: int) -> int:
    assert n != 0
    n, out = abs(n), 0
    while n % 2 == 0:
        out += 1
        n //= 2
    return out


def block_step(z: int, d: int) -> int:
    num = 3**d * z + 2**d
    assert num % (1 << (d + 1)) == 0
    return num // (1 << (d + 1))


def w(d: int, z: int) -> int:
    return (2 ** (d + 1) - 3**d) * z - 2**d


def run_of(z: int, d: int) -> tuple[int, int]:
    """(length, terminal z) of the maximal depth-d run starting at z."""
    length = 0
    while v2(z) == d:
        z = block_step(z, d)
        length += 1
    return length, z


def exact_renewal_laws(limit: int = 400000) -> dict[str, object]:
    r23 = r32 = 0
    for z in range(4, limit, 4):
        d = v2(z)
        if d == 2:
            length, term = run_of(z, 2)
            check(length == v2(w(2, z)) // 3, f"run length d=2 at z={z}")
            e = v2(w(2, term))
            check(e == v2(w(2, z)) % 3, f"terminal valuation d=2 at z={z}")
            if e != 2:
                continue
            mu = w(2, term) // 4
            check(mu % 2 != 0, f"mu not odd at z={z}")
            # R23
            check(v2(w(3, term)) == 2 + v2(11 * mu + 9), f"R23 at z={z}")
            # survival gate
            survived = v2(term) == 3
            check(survived == (v2(11 * mu + 9) >= 2), f"R23 gate at z={z}")
            check(survived == (mu % 4 == 1), f"R23 mu mod 4 gate at z={z}")
            if survived:
                s, _ = run_of(term, 3)
                check(s == (2 + v2(11 * mu + 9)) // 4, f"R23 next run length at z={z}")
            r23 += 1
        elif d == 3:
            length, term = run_of(z, 3)
            check(length == v2(w(3, z)) // 4, f"run length d=3 at z={z}")
            e = v2(w(3, term))
            check(e == v2(w(3, z)) % 4, f"terminal valuation d=3 at z={z}")
            if e != 2:
                continue
            nu = w(3, term) // 4
            check(nu % 2 != 0, f"nu not odd at z={z}")
            check((nu - 9) % 11 == 0, f"11 does not divide nu-9 at z={z}")
            # R32
            check(v2(w(2, term)) == 2 + v2(nu - 9), f"R32 at z={z}")
            check(v2(term) == 2, f"R32 exit depth not 2 at z={z}")
            r, _ = run_of(term, 2)
            check(r == v2(w(2, term)) // 3, f"R32 next run length at z={z}")
            r32 += 1
    return {"depth2_run_starts_tested": r23, "depth3_run_starts_tested": r32,
            "seed_limit": limit}


def census(limit: int = 3000000) -> dict[str, object]:
    """How often do real germs pass each renewal gate?"""
    gate23 = Counter()      # survived the 2->3 switch?
    gate23_cont = Counter()  # ... and past the following depth-3 run?
    gate32_cont = Counter()  # past the following depth-2 run?
    v2_11mu9 = Counter()
    v2_nu9 = Counter()
    for z in range(4, limit, 4):
        if v2(z) != 2:
            continue
        _, term = run_of(z, 2)
        if v2(w(2, term)) != 2:
            gate23["exit_not_e2"] += 1
            continue
        mu = w(2, term) // 4
        k = v2(11 * mu + 9)
        v2_11mu9[min(k, 9)] += 1
        if k < 2:
            gate23["died_at_switch"] += 1
            continue
        gate23["survived_switch"] += 1
        gate23_cont["cont" if k % 4 == 0 else "died_after_3run"] += 1
        if k % 4 != 0:
            continue
        # we are now at a depth-3 run start that continues; test the 3->2 gate
        _, term3 = run_of(term, 3)
        nu = w(3, term3) // 4
        kk = v2(nu - 9)
        v2_nu9[min(kk, 9)] += 1
        gate32_cont["cont" if kk % 3 == 0 else "died_after_2run"] += 1
    return {
        "seed_limit": limit,
        "gate_2to3": dict(gate23),
        "gate_2to3_continuation": dict(gate23_cont),
        "gate_3to2_continuation": dict(gate32_cont),
        "v2_of_11mu_plus_9_histogram": dict(sorted(v2_11mu9.items())),
        "v2_of_nu_minus_9_histogram": dict(sorted(v2_nu9.items())),
        "measured_p_cont_after_2to3":
            round(gate23_cont["cont"] / max(1, sum(gate23_cont.values())), 5),
        "measured_p_cont_after_3to2":
            round(gate32_cont["cont"] / max(1, sum(gate32_cont.values())), 5),
        "heuristic_p_cont_after_2to3": str(Fraction(2, 15)),
        "heuristic_p_cont_after_3to2": str(Fraction(1, 7)),
    }


def main() -> int:
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("converge_renewal_law.json")
    laws = exact_renewal_laws()
    cen = census()
    report = {"stamp": "167.1", "arithmetic": "exact int", "checks": CHECKS,
              "failures": FAILURES, "exact_renewal_laws": laws, "census": cen}
    out.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(f"checks={CHECKS} failures={len(FAILURES)}")
    for f in FAILURES[:10]:
        print("  FAIL:", f)
    print(f"p(cont | 2->3 switch survived) measured={cen['measured_p_cont_after_2to3']} "
          f"heuristic={cen['heuristic_p_cont_after_2to3']}")
    print(f"p(cont | 3->2) measured={cen['measured_p_cont_after_3to2']} "
          f"heuristic={cen['heuristic_p_cont_after_3to2']}")
    print(f"output={out}")
    return 1 if FAILURES else 0


if __name__ == "__main__":
    raise SystemExit(main())
