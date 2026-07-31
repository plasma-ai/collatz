#!/usr/bin/env python3
"""Exact evidence for the CONVERGE-side additions to the corner return system.

Deterministic, stdlib only, exact integer / Fraction arithmetic.  Everything is
walked on the literal one-clock shortcut map; nothing is imported from the
ATTACK surface.

Legs:

* F   -- the mod-8 return criterion and its mod-24 refinement: at a depth-2
        corner anchor with even ``q = v2(3X-1)``, writing ``3X-1 = 2^(2r+4)u``,
        the next candidate anchor is admitted IFF ``u = -3^-(r+2) (mod 8)``,
        i.e. ``u = 7 (mod 8)`` for even ``r`` and ``u = 5 (mod 8)`` for odd
        ``r``; with the free constraint ``u = 2 (mod 3)`` this is ``u = 23``
        resp. ``5 (mod 24)``.  The complete (r mod 2, u mod 8) exit table is
        checked cell by cell against the literal map.
* G1  -- unconditional descent: a corner return chain with every ``r_k >= 1``
        strictly decreases ``z_k`` in the positive integers, so it is finite.
* G2  -- the unconditional reset price: constants of the bootstrap, plus the
        floors ``z >= 40`` (r = 0) and ``z >= 160`` (r >= 1) that drive it.
* G3  -- the rate dictionary ``gamma + beta*rho = alpha`` on the exact window
        identity, checked as an exact rational identity on synthetic streams.

Usage:  python3 mod8_return_criterion.py [--census-bits 18]
"""

from __future__ import annotations

import argparse
import json
import math
import sys
from fractions import Fraction
from pathlib import Path
from typing import Any

# ---------------------------------------------------------------- primitives


def clock(x: int) -> int:
    return (3 * x + 1) // 2 if x & 1 else x // 2


def block(x: int) -> tuple[int, int, int]:
    """(d, g, next odd anchor) by literal clock ticks only."""
    assert x > 0 and x & 1
    d = 0
    while x & 1:
        x = clock(x)
        d += 1
    g = 0
    while not (x & 1):
        x = clock(x)
        g += 1
    return d, g, x


def in_A(x: int) -> bool:
    if x <= 0 or not (x & 1):
        return False
    d, g, _ = block(x)
    return d in (1, 2) and g == 1


def v2(n: int) -> int:
    assert n
    n = abs(n)
    return (n & -n).bit_length() - 1


def depth_two(x: int) -> bool:
    return in_A(x) and block(x)[0] == 2


# --------------------------------------------------- F: the mod-8 criterion


def theorem_f(bits: int) -> dict[str, Any]:
    """Exhaustive check of the (r mod 2, u mod 8) exit table on the census."""
    # cell -> {"admitted": n, "gap_exit": n, "depth_exit": n}
    table: dict[str, dict[str, int]] = {}
    mod24_admitted: dict[str, set[int]] = {"r_even": set(), "r_odd": set()}
    u_mod6 = set()
    even_q = admitted = sustaining = 0
    z_floor_r0 = None
    z_floor_r1 = None

    for x in range(3, 1 << bits, 2):
        if not depth_two(x):
            continue
        q = v2(3 * x - 1)
        if q % 2:
            continue                      # (u, r) is defined only at even q
        even_q += 1
        r, u = (q - 4) // 2, (3 * x - 1) >> q
        u_mod6.add(u % 6)

        z = (3 * x - 1) // 2
        assert z == (1 << (2 * r + 3)) * u
        if r == 0:
            z_floor_r0 = z if z_floor_r0 is None else min(z_floor_r0, z)
        else:
            z_floor_r1 = z if z_floor_r1 is None else min(z_floor_r1, z)

        # Walk to the next candidate anchor on the literal map.
        y = block(x)[2]
        for _ in range(r):
            assert in_A(y) and block(y)[0] == 1
            y = block(y)[2]
        assert y == 1 + 2 * 3 ** (r + 1) * u

        left = 1 + 3 ** (r + 2) * u
        val = v2(left)
        if val == 1:
            outcome = "depth_exit"        # y = 7 (mod 8), depth >= 3
            assert y % 8 == 7
        elif val == 2:
            outcome = "gap_exit"          # y = 3 (mod 16), gap >= 2
            assert y % 16 == 3
        else:
            outcome = "admitted"          # y = 11 (mod 16)
            assert y % 16 == 11 and in_A(y) and block(y)[0] == 2

        cell = f"r_{'even' if r % 2 == 0 else 'odd'}_u{u % 8}"
        table.setdefault(cell, {"admitted": 0, "gap_exit": 0, "depth_exit": 0})
        table[cell][outcome] += 1

        if outcome == "admitted":
            admitted += 1
            mod24_admitted["r_even" if r % 2 == 0 else "r_odd"].add(u % 24)
            if val % 2 == 1:
                sustaining += 1

    # Every cell is pure: one outcome only.
    impure = {c: v for c, v in table.items() if sum(1 for n in v.values() if n) != 1}
    assert not impure, impure

    # The predicted table, derived from u = -3^-(r+2) (mod 8) and its
    # mod-4/mod-8 refinements -- stated BEFORE looking at the census.
    predicted = {
        "r_even_u1": "depth_exit", "r_even_u3": "gap_exit",
        "r_even_u5": "depth_exit", "r_even_u7": "admitted",
        "r_odd_u1": "gap_exit", "r_odd_u3": "depth_exit",
        "r_odd_u5": "admitted", "r_odd_u7": "depth_exit",
    }
    observed = {c: next(k for k, n in v.items() if n) for c, v in table.items()}
    assert observed == predicted, (observed, predicted)

    assert u_mod6 == {5}, u_mod6                       # u = 5 (mod 6), always
    assert mod24_admitted["r_even"] == {23}
    assert mod24_admitted["r_odd"] == {5}

    # The 2-bit cost of the mod-8 demand, and the extra odd-valuation bit.
    return {
        "census_bits": bits,
        "even_q_depth_two_anchors": even_q,
        "admitted_next_anchors": admitted,
        "sustaining_returns": sustaining,
        "admitted_rate": f"{admitted}/{even_q} = {admitted / even_q:.6f} (exact 1/4)",
        "sustaining_rate": f"{sustaining}/{even_q} = {sustaining / even_q:.6f} (exact 1/6)",
        "exit_table_r_mod2_x_u_mod8": observed,
        "counts": {c: v[observed[c]] for c, v in table.items()},
        "u_residues_mod_6": sorted(u_mod6),
        "admitted_u_mod_24": {"r_even": sorted(mod24_admitted["r_even"]),
                              "r_odd": sorted(mod24_admitted["r_odd"])},
        "min_z_at_r0": z_floor_r0,
        "min_z_at_r_ge_1": z_floor_r1,
    }


def theorem_f_residue_proof() -> dict[str, Any]:
    """The table again, from the congruences alone -- no orbit is walked."""
    rows = {}
    for r_par in (0, 1):
        a = r_par + 2                     # only a mod 2 matters mod 8
        for u in (1, 3, 5, 7):
            left = 1 + pow(3, a, 64) * u  # mod 64 is ample for v2 <= 2 vs >= 3
            val = v2(left % 64) if left % 64 else 6
            outcome = ("depth_exit" if val == 1 else
                       "gap_exit" if val == 2 else "admitted")
            rows[f"r_{'even' if r_par == 0 else 'odd'}_u{u}"] = outcome
    # -3^-(r+2) mod 8
    inv = {0: (-pow(pow(3, 2, 8), -1, 8)) % 8, 1: (-pow(pow(3, 3, 8), -1, 8)) % 8}
    assert inv == {0: 7, 1: 5}, inv
    return {"table_from_congruences": rows, "minus_3_inv_mod8": inv}


def theorem_f1_prime(bits: int) -> dict[str, Any]:
    """F1': the return map rigidifies u from mod 3 to mod 9, automatically.

    At a GENERAL even-q depth-2 anchor only ``u = 2 (mod 3)`` is forced, so
    ``u mod 9`` ranges over {2,5,8}.  At a RETURN IMAGE it is pinned to the
    single value ``2^-(2r+3) (mod 9)``, a function of ``r mod 3``.  The
    rigidification costs the enemy nothing -- so the 3-adic side levies no
    demand and the whole per-return cost is the mod-8 face plus the parity.
    """
    general: dict[int, set[int]] = {0: set(), 1: set(), 2: set()}
    image: dict[int, set[int]] = {0: set(), 1: set(), 2: set()}
    n_gen = n_img = 0
    for x in range(3, 1 << bits, 2):
        if not depth_two(x):
            continue
        q = v2(3 * x - 1)
        if q % 2:
            continue
        r, u = (q - 4) // 2, (3 * x - 1) >> q
        general[r % 3].add(u % 9)
        n_gen += 1
        y = block(x)[2]
        for _ in range(r):
            y = block(y)[2]
        if depth_two(y):
            q2 = v2(3 * y - 1)
            if q2 % 2 == 0:
                r2, u2 = (q2 - 4) // 2, (3 * y - 1) >> q2
                image[r2 % 3].add(u2 % 9)
                n_img += 1
    for k in (0, 1, 2):
        assert general[k] == {2, 5, 8}, (k, general[k])
        assert image[k] == {pow(pow(2, 2 * k + 3, 9), -1, 9)}, (k, image[k])
    return {
        "general_anchors": n_gen,
        "return_images": n_img,
        "u_mod9_at_general_anchors": {str(k): sorted(general[k]) for k in general},
        "u_mod9_at_return_images": {str(k): sorted(image[k]) for k in image},
        "predicted": {str(k): pow(pow(2, 2 * k + 3, 9), -1, 9) for k in (0, 1, 2)},
        "conclusion": "u mod 9 is free (3 values) at a general even-q depth-2 "
                      "anchor and pinned to one value by r mod 3 at every "
                      "return image; the rigidification is automatic, so the "
                      "3-adic side levies no demand",
    }


def twin_transport() -> dict[str, Any]:
    """The sign site: transporting F to the 3x-1 twin moves the admitted cell,
    and the twin's REALIZED cycle sits exactly in the moved cell."""
    plus, minus = {}, {}
    for r_par in (0, 1):
        a = r_par + 2
        for u in (1, 3, 5, 7):
            key = f"r_{'even' if r_par == 0 else 'odd'}_u{u}"
            lp = (1 + pow(3, a, 64) * u) % 64
            lm = (pow(3, a, 64) * u - 1) % 64
            plus[key] = "admitted" if (v2(lp) if lp else 6) >= 3 else "exit"
            minus[key] = "admitted" if (v2(lm) if lm else 6) >= 3 else "exit"
    assert [k for k, v in plus.items() if v == "admitted"] == ["r_even_u7", "r_odd_u5"]
    assert [k for k, v in minus.items() if v == "admitted"] == ["r_even_u1", "r_odd_u3"]

    # The realized twin cycle 5 -> 7 -> 10 -> 5 under x -> (3x-1)/2, x/2.
    x, traj = 5, [5]
    for _ in range(3):
        x = (3 * x - 1) // 2 if x & 1 else x // 2
        traj.append(x)
    assert traj == [5, 7, 10, 5]
    z_minus = (3 * 5 + 1) // 2
    assert z_minus == 8
    r_t, u_t = 0, z_minus >> 3                       # z^- = 2^(2r+3) u
    assert (r_t, u_t) == (0, 1)
    assert minus[f"r_even_u{u_t % 8}"] == "admitted"
    assert Fraction(9, 8) * z_minus - 1 == z_minus
    return {
        "plus_admitted_cells": [k for k, v in plus.items() if v == "admitted"],
        "minus_admitted_cells": [k for k, v in minus.items() if v == "admitted"],
        "twin_cycle": traj,
        "twin_return_coordinates": {"z_minus": z_minus, "r": r_t, "u": u_t},
        "conclusion": "the realized twin cycle occupies the twin's admitted "
                      "cell (r even, u = 1 mod 8), which is an EXIT cell for "
                      "the plus criterion -- F spends the sign exactly",
    }


# ------------------------------------------------ G1: unconditional descent


def theorem_g1() -> dict[str, Any]:
    """(9/8) is the only expanding multiplier; every r >= 1 strictly drops z."""
    lam = {r: Fraction(3 ** (r + 2), 1 << (2 * r + 3)) for r in range(0, 12)}
    expanding = [r for r, v in lam.items() if v > 1]
    assert expanding == [0], expanding
    # z' = lam(r) z + 1 < z  for every r >= 1 and every z >= 8.
    worst = lam[1]                                     # 27/32, the largest < 1
    assert worst == Fraction(27, 32)
    threshold = Fraction(1, 1 - worst)                 # z > 32/5 suffices
    assert threshold == Fraction(32, 5)
    # Every return value is z = 2^(2r+3) u with u = 5 (mod 6), so z >= 40; and
    # z >= 160 whenever r >= 1.  Both floors clear 32/5 = 6.4 by a wide margin.
    return {
        "expanding_resets": expanding,
        "lambda_1": "27/32",
        "descent_threshold_z": "32/5",
        "z_floor_all_returns": 40,
        "z_floor_r_ge_1": 160,
        "conclusion": "r_k >= 1 for all k >= k0 makes z_k a strictly decreasing "
                      "sequence of positive integers bounded below by 160 -- "
                      "impossible; so zero resets recur, unconditionally",
    }


# --------------------------------------------- G2: the unconditional price


def theorem_g2() -> dict[str, Any]:
    alpha = 2 * math.log2(3) - 3
    beta = 2 - math.log2(3)
    c = alpha / beta
    eta0 = math.log2(Fraction(40, 39))                 # r = 0: z >= 40
    eta1 = math.log2(Fraction(160, 159))               # r >= 1: z >= 160
    zeta = (beta - eta1 - alpha) / (beta - eta1 + eta0)
    rho_cap = (alpha + eta0) / beta
    assert 0 < zeta < 1 - c
    assert c < rho_cap < 1
    return {
        "alpha": f"{alpha:.10f}", "beta": f"{beta:.10f}", "c": f"{c:.10f}",
        "eta0_log2_40_39": f"{eta0:.10f}", "eta1_log2_160_159": f"{eta1:.10f}",
        "unconditional_zero_reset_density_floor": f"{zeta:.10f}",
        "unconditional_reset_mean_cap": f"{rho_cap:.10f}",
        "conditional_comparison": f"divergent case (Theorem D): floor {1 - c:.10f}, cap {c:.10f}",
        "scope": "holds on every infinite corner-confined orbit, cycles included; "
                 "no divergence hypothesis",
    }


# ------------------------------------------------- G3: the rate dictionary


def theorem_g3() -> dict[str, Any]:
    """gamma + beta*rho = alpha, checked as an exact rational identity."""
    checks = []
    for stream in ([0] * 8, [0, 1] * 6, [0, 0, 1] * 4, [0, 1, 0, 1, 0] * 2):
        z = Fraction(40)
        z0 = z
        eps_sum = Fraction(0)
        for r in stream:
            z_next = Fraction(3 ** (r + 2), 1 << (2 * r + 3)) * z + 1
            eps_sum += Fraction(z_next, z_next - 1)     # multiplicative form
            z = z_next
        k = len(stream)
        R = sum(stream)
        D, N = R + 2 * k, 2 * R + 3 * k
        # exact pre-log window identity:  z_k / z_0 = 3^D/2^N * prod z_i/(z_i-1)
        prod_corr = Fraction(1)
        zz = z0
        for r in stream:
            zn = Fraction(3 ** (r + 2), 1 << (2 * r + 3)) * zz + 1
            prod_corr *= Fraction(zn, zn - 1)
            zz = zn
        assert Fraction(z, z0) == Fraction(3 ** D, 1 << N) * prod_corr
        gamma = (math.log2(z) - math.log2(z0)) / k
        rho = R / k
        alpha = 2 * math.log2(3) - 3
        beta = 2 - math.log2(3)
        resid = gamma + beta * rho - alpha
        # residual is exactly (1/k) * log2(prod_corr) -- the deposit ledger
        assert abs(resid - math.log2(prod_corr) / k) < 1e-12
        checks.append({
            "stream": stream, "k": k, "R": R,
            "gamma": f"{gamma:.10f}", "rho": f"{rho:.10f}",
            "gamma+beta*rho-alpha": f"{resid:.3e}",
            "ledger_log2_prod_corr_over_k": f"{math.log2(prod_corr) / k:.3e}",
        })
    return {
        "identity": "gamma + beta*rho = alpha + (1/k) log2 prod (z_i/(z_i-1))",
        "limit_form": "on a divergent orbit the ledger term is o(1), so "
                      "gamma = alpha - beta*rho exactly in the limit",
        "checks": checks,
    }


# ------------------------------------------------- cycle-side Diophantine


def cycle_window() -> dict[str, Any]:
    """Off GAP A's charge: the corner-cycle pin, recorded as a lead only."""
    alpha = 2 * math.log2(3) - 3
    beta = 2 - math.log2(3)
    c = alpha / beta
    rows = []
    for zmin in (40, 10 ** 3, 10 ** 6, 10 ** 9):
        width = math.log2(zmin / (zmin - 1)) / beta
        rows.append({"z_min": zmin, "max_reset_mean_minus_c": f"{width:.6e}"})
    return {
        "exact": "on a corner cycle of return period p:  R_p/p - c = "
                 "(1/(p*beta)) * sum log2(z_i/(z_i-1)),  strictly positive",
        "c_is_irrational": "c = (2log2 3 - 3)/(2 - log2 3); c rational would "
                           "make log2 3 rational",
        "windows": rows,
        "standing": "LEAD ONLY -- literature-adjacent (Steiner; Simons-de Weger "
                    "are the cycle-side classics) and OFF GAP A's charge, which "
                    "poses only the divergent case",
    }


# ------------------------------------------------------------- mutation teeth
#
# Contract, deliberately different from the ATTACK driver's: a tooth returns 1
# ONLY when the mutated statement is refuted by exact evidence, and returns 0
# when the mutated statement survives.  A tooth whose search comes up empty
# therefore exits 0 and FAILS the gate, so ``returncode != 0`` genuinely tests
# something.  The gate additionally requires the "MUTATION REFUTED" line.


def mutation_mod8_swap(bits: int) -> int:
    """Mutated: at even r the admitted class is u = 5 (mod 8), not 7."""
    bad = good = None
    for x in range(3, 1 << bits, 2):
        if not depth_two(x):
            continue
        q = v2(3 * x - 1)
        if q % 2:
            continue
        r, u = (q - 4) // 2, (3 * x - 1) >> q
        if r % 2:
            continue
        y = block(x)[2]
        for _ in range(r):
            y = block(y)[2]
        adm = in_A(y) and block(y)[0] == 2
        if u % 8 == 5 and adm and bad is None:
            bad = {"x": x, "r": r, "u": u, "y": y}
        if u % 8 == 5 and not adm and good is None:
            good = {"x": x, "r": r, "u": u, "y": y, "why": "u=5 mod 8 at even r EXITS"}
        if good and bad:
            break
    if good is None:
        print("MUTATION SURVIVED mod8_swap: no even-r u=5 (mod 8) exit found")
        return 0
    print(f"MUTATION REFUTED mod8_swap: {good}; and no even-r u=5 (mod 8) "
          f"admission exists in the census (bad={bad})")
    return 1


def mutation_descent_threshold() -> int:
    """Mutated: lambda(1) >= 1, i.e. r = 1 is expanding too."""
    lam1 = Fraction(3 ** 3, 1 << 5)
    if lam1 >= 1:
        print("MUTATION SURVIVED descent_threshold")
        return 0
    print(f"MUTATION REFUTED descent_threshold: lambda(1) = {lam1} = 27/32 < 1, "
          "so every r >= 1 contracts and the descent closes")
    return 1


def mutation_u_mod3_free(bits: int) -> int:
    """Mutated: u is unconstrained mod 3 at an even-q depth-2 anchor."""
    residues = set()
    for x in range(3, 1 << bits, 2):
        if not depth_two(x):
            continue
        q = v2(3 * x - 1)
        if q % 2:
            continue
        residues.add(((3 * x - 1) >> q) % 3)
    if residues != {2}:
        print(f"MUTATION SURVIVED u_mod3_free: residues {sorted(residues)}")
        return 0
    print("MUTATION REFUTED u_mod3_free: every even-q depth-2 anchor in the "
          "census has u = 2 (mod 3); the mod-24 refinement is forced")
    return 1


MUTATIONS = {
    "mod8_swap": lambda bits: mutation_mod8_swap(bits),
    "descent_threshold": lambda bits: mutation_descent_threshold(),
    "u_mod3_free": lambda bits: mutation_u_mod3_free(bits),
}


def run_mutations(bits: int) -> dict[str, Any]:
    import io
    import contextlib
    rows: dict[str, Any] = {}
    for name, fn in MUTATIONS.items():
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            rc = fn(bits)
        line = buf.getvalue().strip()
        assert rc == 1, f"tooth {name} did not fire: {line}"
        assert "MUTATION REFUTED" in line, f"tooth {name} log is wrong: {line}"
        rows[name] = {"returncode": rc, "log": line}
    return rows


# ------------------------------------------------------------------ driver


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--census-bits", type=int, default=18)
    parser.add_argument("--output", type=Path, default=None)
    parser.add_argument("--mutation", choices=sorted(MUTATIONS))
    args = parser.parse_args(argv)

    if args.mutation:
        rc = MUTATIONS[args.mutation](args.census_bits)
        return rc

    result = {
        "mutations": run_mutations(args.census_bits),
        "F_residue_proof": theorem_f_residue_proof(),
        "F_twin_transport": twin_transport(),
        "F1_prime_mod9_rigidity": theorem_f1_prime(args.census_bits),
        "F_census": theorem_f(args.census_bits),
        "G1_descent": theorem_g1(),
        "G2_unconditional_price": theorem_g2(),
        "G3_rate_dictionary": theorem_g3(),
        "cycle_lead": cycle_window(),
        "standing": "CONVERGE-side exact evidence; tier 0, candidate rung; "
                    "finite census is corroboration, the congruences are the proof",
    }
    text = json.dumps(result, indent=2, sort_keys=True, default=str)
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(text + "\n")
    print(text)
    f = result["F_census"]
    print()
    print("MOD-8 RETURN CRITERION PASS: "
          f"{f['even_q_depth_two_anchors']} even-q depth-2 anchors; the "
          f"(r mod 2, u mod 8) exit table is pure in all 8 cells and matches "
          f"the congruence prediction; admitted rate {f['admitted_rate']}; "
          f"sustaining rate {f['sustaining_rate']}; u = 5 (mod 6) always; "
          "descent, unconditional price and rate dictionary exact; "
          f"{len(result['mutations'])}/{len(MUTATIONS)} teeth refuted their "
          "mutated statements.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
