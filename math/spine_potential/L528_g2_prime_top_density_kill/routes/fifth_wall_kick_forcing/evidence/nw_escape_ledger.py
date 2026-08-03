#!/usr/bin/env python3
"""CONVERGE 167.1 — the escape ledger behind Theorem CSD's corollary.

CSD (see CONVERGENCE.md §5) closes the normalized echo coordinates: on a
kick-free tail the state (q,S,m) converges, so every continuous finite-lag
reader of it converges and cannot carry a uniform or one-signed divergent toll.
The residual is therefore an instrument reading data that does NOT converge.
This driver enumerates the divergent data actually available on a kick-free
tail and checks, in exact arithmetic, which pose clause each candidate fails.

Everything checked here is either an immediate corollary of the filed UNIFIED
RUN LAW (`leads/steady_drift_return_residual/_index.md` §4) or a direct
computation; no novelty is claimed for the laws themselves.  The point of the
ledger is the tradeoff it makes exact: in these coordinates a uniform toll and
a bound in the drift direction are mutually exclusive.

Exit 0 iff every check passes.
"""

from __future__ import annotations

import json
import math
import sys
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


def odd_part(n: int) -> int:
    assert n != 0
    n = abs(n)
    while n % 2 == 0:
        n //= 2
    return n


def block_step(z: int, d: int) -> int:
    num = 3**d * z + 2**d
    assert num % (1 << (d + 1)) == 0
    return num // (1 << (d + 1))


def w(d: int, z: int) -> int:
    """The filed run coordinate w_d(z) = (2^{d+1} - 3^d) z - 2^d."""
    return (2 ** (d + 1) - 3**d) * z - 2**d


def germ_of(z0: int, cap: int = 400) -> list[int]:
    word, z = [], z0
    while len(word) < cap:
        d = v2(z)
        if d not in (2, 3):
            break
        word.append(d)
        z = block_step(z, d)
    return word


def within_run_laws() -> dict[str, object]:
    """(a) w_d is multiplied by exactly 3^d / 2^{d+1} per depth-d block;
    (b) hence odd_part(w_d) is multiplied by EXACTLY 3^d per block;
    (c) hence Lambda := log2 odd_part(w_d(z)) rises by exactly d*log2(3) per
        block, is bounded BELOW by 0, and is unbounded ABOVE -- a uniform toll
        with no bound in the drift direction.
    """
    rows = []
    for d in (2, 3):
        checked = 0
        max_lambda = 0.0
        for z in range(4, 60000):
            if v2(z) != d:
                continue
            wz = w(d, z)
            if wz == 0:
                continue
            zz, prev = z, wz
            steps = 0
            while v2(zz) == d:
                nxt_z = block_step(zz, d)
                nxt_w = w(d, nxt_z)
                # (a) exact multiplier
                check(Fraction(nxt_w) == Fraction(prev) * Fraction(3**d, 2 ** (d + 1)),
                      f"multiplier d={d} z={z} step={steps}")
                # (b) exact odd-part law
                check(odd_part(nxt_w) == 3**d * odd_part(prev),
                      f"odd-part law d={d} z={z} step={steps}")
                # (c) exact valuation drop
                check(v2(nxt_w) == v2(prev) - (d + 1),
                      f"valuation drop d={d} z={z} step={steps}")
                prev, zz = nxt_w, nxt_z
                steps += 1
            max_lambda = max(max_lambda, math.log2(odd_part(prev)))
            check(odd_part(w(d, z)) >= 1, f"odd part below 1 at z={z}")
            checked += 1
        rows.append({"d": d, "seeds": checked, "toll_per_block_bits": d * math.log2(3),
                     "max_Lambda_observed_bits": round(max_lambda, 3)})
    return {"letters": rows}


def switch_law() -> dict[str, object]:
    """The two run coordinates are affinely related by the I7 constant 36:
    w_3 = 11 w_2 + 36 identically (equivalently 11(z+4) - 36 = 11z + 8).
    The switch is where the +1 enters; within a run the law is sign-free.
    """
    for z in range(-500, 5000):
        check(w(3, z) == 11 * w(2, z) + 36, f"switch relation at z={z}")
    # the valuation dictionary that makes the run-exit law asymmetric
    for z in range(4, 200000, 2):
        a, b = v2(z), v2(w(3, z))
        if a == 2:
            check(b == 2, f"dict v2(z)=2 -> v2(w3)=2 broken at z={z}")
        elif a == 3:
            check(b >= 4, f"dict v2(z)=3 -> v2(w3)>=4 broken at z={z}")
        elif a >= 4:
            check(b == 3, f"dict v2(z)>=4 -> v2(w3)=3 broken at z={z}")
        else:
            check(b == a, f"dict v2(z)<=1 -> v2(w3)=v2(z) broken at z={z}")
    return {"relation": "w_3 = 11 w_2 + 36", "constant": 36}


def escape_table() -> list[dict[str, object]]:
    """Every divergent datum available on a kick-free tail, with the clause it
    fails.  Checked on a real germ where a numeric statement is made.
    """
    # a real germ with a nonempty pinned segment (verified in
    # converge_independent.py): z0 = 7782396
    z0 = 7782396
    word = germ_of(z0)
    check(word == [2, 2, 2, 2, 3, 3, 2, 3, 2], f"germ changed: {word}")
    zs, z = [z0], z0
    for d in word:
        z = block_step(z, d)
        zs.append(z)
    ns, ds = [0], [0]
    for d in word:
        ns.append(ns[-1] + d + 1)
        ds.append(ds[-1] + d)

    # scale and orbit both diverge, monotonically
    for j in range(len(word)):
        check(ns[j + 1] > ns[j], f"clock not increasing at {j}")
        check(zs[j + 1] > zs[j], f"orbit not increasing at {j}")
    # the seed's 2-adic expansion is FINITE on a kick-free tail: m is an
    # ordinary integer, so "fine digits of the seed at unbounded scale" is not
    # available data -- the fine digits belong to the ORBIT.
    check(z0 == odd_part(z0) * 2 ** v2(z0), "z0 not a finite 2-adic integer")
    # the bounded arithmetic readers really are bounded (hence no unbounded
    # drift), and the unbounded ones really are unbounded (hence no bound)
    depths = [v2(zs[j]) for j in range(len(word))]
    check(set(depths) <= {2, 3}, "depth reader left its bounded range")
    budgets = [v2(w(word[j], zs[j])) for j in range(len(word))]
    check(all(b >= word[j] + 1 for j, b in enumerate(budgets)), "budget below admissibility")
    lambdas = [math.log2(odd_part(w(word[j], zs[j]))) for j in range(len(word))]

    rows = [
        {"datum": "clock N_j (= D_j + j)", "diverges": True,
         "bounded_reader?": "no -- affine in j",
         "fails": "boundedness (obstruction-log face A)"},
        {"datum": "orbit z_j", "diverges": True,
         "bounded_reader?": "no -- log z_j is affine in the run data",
         "fails": "boundedness; normalizing by the growth shell makes the toll "
                  "summable (face D, and claim 2's P)"},
        {"datum": "carry B_j", "diverges": True,
         "bounded_reader?": "S = B/3^D is bounded but converges",
         "fails": "killed by CSD (S is a coordinate of the convergent state)"},
        {"datum": "odd part of w_d(z_j)", "diverges": True,
         "bounded_reader?": "no -- Lambda rises by exactly d*log2 3 per block",
         "fails": "boundedness in the drift direction; uniform toll but no ceiling",
         "observed_Lambda_bits": [round(x, 3) for x in lambdas]},
        {"datum": "budget v2(w_d(z_j))", "diverges": False,
         "bounded_reader?": "itself -- but sawtooth, not one-signed",
         "fails": "one-signedness (renewals at switches)",
         "observed": budgets},
        {"datum": "depth letter d_j = v2(z_j)", "diverges": False,
         "bounded_reader?": "itself, in {2,3}",
         "fails": "one-signedness (no drift at all)", "observed": depths},
        {"datum": "z_j mod fixed modulus", "diverges": False,
         "bounded_reader?": "itself",
         "fails": "pre-walled: fixed-horizon / finite-fiber fence"},
        {"datum": "frac(D_j log2 3)", "diverges": False,
         "bounded_reader?": "itself",
         "fails": "pre-walled: mantissa-equidistribution shape, graded dead"},
    ]
    return rows


def main() -> int:
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("converge_escape_ledger.json")
    runs = within_run_laws()
    switch = switch_law()
    table = escape_table()
    report = {"stamp": "167.1", "arithmetic": "exact int/Fraction",
              "checks": CHECKS, "failures": FAILURES,
              "within_run_laws": runs, "switch_law": switch,
              "escape_ledger": table}
    out.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(f"checks={CHECKS} failures={len(FAILURES)}")
    for f in FAILURES[:10]:
        print("  FAIL:", f)
    print(f"output={out}")
    return 1 if FAILURES else 0


if __name__ == "__main__":
    raise SystemExit(main())
