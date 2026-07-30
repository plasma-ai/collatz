# 4.8
"""ATTACK 4.8 safe rerun of the 4.7 Z-FLOOR and EXPOSURE-INERT checks.

Independent of the attack's drivers (no import, no shared helper): every
quantity is recomputed here from the map definition with exact integers.

Two adopted tier-0 statements under test (no verification tier is claimed):

  Z-FLOOR.  For a positive integer n and its shortcut-T orbit, write
  d_a = v2(T^a(n)+1) and O_a = #{j<a : T^j(n) odd}.  Let
  u_a = 3^{-O_a} in Z_2 and let Z^+[a,a+d_a) be the anchored mismatch cost
  of P2's (Z) over the descending run.  Then FOR EVERY a >= bitlength(n),
      Z^+[a, a+d_a) = d_a - popcount(u_a mod 2^{d_a}),
  and this is >= 1 whenever d_a >= 3.  The hypothesis a >= bitlength(n) is
  necessary: below it the low bits of n interfere with the anchor and the
  identity fails, which this harness measures rather than assumes.

  EXPOSURE-INERT.  The diagonal exposure of P2's (E) satisfies
  e_t^+ = bit_t(n) for every t, hence sum_t e_t^+ = popcount(n) exactly and
  Delta^+[a,b) = 0 for every a >= bitlength(n).
"""

from __future__ import annotations

import argparse
import json


def v2(x: int) -> int:
    return (x & -x).bit_length() - 1


def T(x: int) -> int:
    return (3 * x + 1) // 2 if x & 1 else x // 2


def orbit_word(seed: int, steps: int) -> tuple[list[int], list[int]]:
    """Parity word and value list of the first `steps` steps."""
    word, values, x = [], [], seed
    for _ in range(steps):
        values.append(x)
        word.append(x & 1)
        x = T(x)
    values.append(x)
    return word, values


def compose(word: list[int]) -> tuple[int, int]:
    """(O_N, c_N) with c_N = sum over one-positions j of 3^(O_N-O_j-1) 2^j."""
    O, c = 0, 0
    for j, bit in enumerate(word):
        if bit:
            c = 3 * c + (1 << j)
            O += 1
    return O, c


def anchored_bits(word: list[int], a: int, length: int) -> int:
    """q_a^+ mod 2^(a+length): the fixed-anchor D1 predictor of P2's (Z)."""
    O, c = compose(word[:a])
    modulus = 1 << (a + length)
    return (-c * pow(pow(3, O, modulus), -1, modulus)) % modulus


def z_floor_row(seed: int, a: int, word: list[int], values: list[int]) -> dict:
    """One Z-FLOOR cell: the exact count and both sides of the identity."""
    d = v2(values[a] + 1)
    O = sum(word[:a])
    modulus = 1 << d
    u = pow(pow(3, O, modulus), -1, modulus) if d else 0
    # left side: the anchored mismatch cost over the descending run
    q = anchored_bits(word, a, d)
    cost = sum(((q >> (a + s)) & 1) ^ word[a + s] for s in range(d))
    # right side: zeros among the low d bits of the unit u_a
    zeros = d - bin(u).count("1") if d else 0
    return {
        "seed": seed,
        "a": a,
        "d": d,
        "O": O,
        "u_mod_2d": u,
        "Z_plus_run": cost,
        "d_minus_popcount_u": zeros,
        "identity_holds": cost == zeros,
        "run_is_all_ones": all(word[a + s] == 1 for s in range(d)),
        "floor_holds_if_d_ge_3": (cost >= 1) if d >= 3 else None,
    }


def check_z_floor(max_seed: int, steps: int) -> dict:
    rows, cells, ident_fail, floor_fail, run_fail = [], 0, 0, 0, 0
    deep_cells, min_cost_deep, worst = 0, None, None
    below_cells, below_ident_fail = 0, 0
    for seed in range(1, max_seed + 1):
        word, values = orbit_word(seed, steps)
        blen = seed.bit_length()
        for a in range(steps):
            d = v2(values[a] + 1)
            if d == 0 or a + d > steps:
                continue
            r = z_floor_row(seed, a, word, values)
            # the run structure is unconditional; the identity is claimed only
            # in the regime a >= bitlength(n), and the below-regime is measured
            # as a control that the hypothesis is necessary, not decorative.
            if not r["run_is_all_ones"]:
                run_fail += 1
                rows.append({"FAIL_run_structure": r})
            if a < blen:
                below_cells += 1
                if not r["identity_holds"]:
                    below_ident_fail += 1
                continue
            cells += 1
            if not r["identity_holds"]:
                ident_fail += 1
                rows.append({"FAIL_identity": r})
            if d >= 3:
                deep_cells += 1
                if r["Z_plus_run"] < 1:
                    floor_fail += 1
                    rows.append({"FAIL_floor": r})
                if min_cost_deep is None or r["Z_plus_run"] < min_cost_deep:
                    min_cost_deep = r["Z_plus_run"]
                    worst = r
    # Safe exact check of the group-theoretic core.  The adopted 4.7 runner
    # materialized all powers modulo 2^d and therefore needs about 2^(d-2)
    # integers at depth d.  Here the exclusion is proved after reduction
    # modulo 8: all powers of 3 lie in {1,3}, whereas -1 is 7.  The order
    # recorded below is certified independently by modular exponentiation,
    # without enumerating the subgroup.
    mod8_power_states = {1, 3}
    assert {(3 * x) % 8 for x in mod8_power_states} == mod8_power_states
    assert ((-1) % 8) not in mod8_power_states
    minus_one_witness = []
    for d in range(3, 33):
        mod = 1 << d
        order = 1 << (d - 2)
        assert pow(3, order, mod) == 1
        assert pow(3, order // 2, mod) != 1
        minus_one_in_span = ((mod - 1) % 8) in mod8_power_states
        minus_one_witness.append(
            {
                "d": d,
                "order_of_3": order,
                "minus_one_in_span": minus_one_in_span,
                "certificate": "powers of 3 reduce mod 8 to {1,3}; -1 reduces to 7",
            }
        )
    return {
        "seeds": max_seed,
        "steps_per_seed": steps,
        "cells": cells,
        "identity_failures": ident_fail,
        "control_cells_a_below_bitlength": below_cells,
        "control_identity_failures_below_bitlength": below_ident_fail,
        "run_structure_failures": run_fail,
        "deep_cells_d_ge_3": deep_cells,
        "floor_failures_d_ge_3": floor_fail,
        "min_Z_plus_over_deep_cells": min_cost_deep,
        "min_cost_witness": worst,
        "minus_one_not_in_span_of_3": all(
            not r["minus_one_in_span"] for r in minus_one_witness
        ),
        "span_rows": minus_one_witness[:4] + minus_one_witness[-2:],
        "failures": rows[:8],
    }


def check_exposure_inert(max_seed: int, steps: int) -> dict:
    """e_t^+ = bit_t(n); total budget = popcount(n); late intervals cost 0."""
    cells, bit_fail, total_fail, late_fail = 0, 0, 0, 0
    examples = []
    for seed in range(1, max_seed + 1):
        word, _ = orbit_word(seed, steps)
        # exposure bits from the carrier recurrence, computed independently
        exposure = []
        for N in range(steps):
            O, c = compose(word[:N])
            mod = 1 << (N + 1)
            q = (-c * pow(pow(3, O, mod), -1, mod)) % mod
            exposure.append(((q >> N) & 1) ^ word[N])
        for t in range(steps):
            cells += 1
            if exposure[t] != ((seed >> t) & 1):
                bit_fail += 1
        if sum(exposure) != bin(seed & ((1 << steps) - 1)).count("1"):
            total_fail += 1
        blen = seed.bit_length()
        if blen < steps and sum(exposure[blen:]) != 0:
            late_fail += 1
        if seed <= 5:
            examples.append(
                {
                    "seed": seed,
                    "bitlength": blen,
                    "popcount": bin(seed).count("1"),
                    "total_exposure": sum(exposure),
                    "exposure_beyond_bitlength": sum(exposure[blen:]),
                }
            )
    return {
        "seeds": max_seed,
        "steps_per_seed": steps,
        "cells": cells,
        "bit_identity_failures": bit_fail,
        "total_budget_failures": total_fail,
        "late_interval_nonzero_failures": late_fail,
        "examples": examples,
    }


def check_bw_expose_refutation(max_seed: int, steps: int) -> dict:
    """Every window past bitlength(n) has Delta^+ = 0 -- BW-EXPOSE's item 3
    second conjunct is unsatisfiable on every orbit that exists."""
    windows, nonzero = 0, 0
    for seed in range(1, max_seed + 1):
        word, _ = orbit_word(seed, steps)
        exposure = []
        for N in range(steps):
            O, c = compose(word[:N])
            mod = 1 << (N + 1)
            q = (-c * pow(pow(3, O, mod), -1, mod)) % mod
            exposure.append(((q >> N) & 1) ^ word[N])
        blen = seed.bit_length()
        for a in range(blen, steps):
            for b in range(a + 1, steps + 1):
                windows += 1
                if sum(exposure[a:b]) != 0:
                    nonzero += 1
    return {
        "seeds": max_seed,
        "steps_per_seed": steps,
        "late_windows_tested": windows,
        "windows_with_positive_diagonal_charge": nonzero,
        "verdict": (
            "no late window on any tested orbit carries positive diagonal charge"
            if nonzero == 0
            else "REFUTED"
        ),
    }


def main() -> int:
    p = argparse.ArgumentParser()
    p.add_argument("--max-seed", type=int, default=400)
    p.add_argument("--steps", type=int, default=48)
    p.add_argument("--output", default="converge_new_results.json")
    args = p.parse_args()

    print("4.8")
    out = {
        "iteration": "4.8",
        "author": "ATTACK 4.8 safe rerun; tier 0 author-recorded",
        "provenance": (
            "Copied from adopted CONVERGE 4.7 runner; replaced only its "
            "exponential subgroup enumeration with a mod-8 certificate."
        ),
        "arithmetic": "exact Python integers; no float; no third-party package",
        "z_floor": check_z_floor(args.max_seed, args.steps),
        "exposure_inert": check_exposure_inert(args.max_seed, args.steps),
        "bw_expose_refutation": check_bw_expose_refutation(
            min(args.max_seed, 120), min(args.steps, 32)
        ),
    }
    zf, ei, bw = out["z_floor"], out["exposure_inert"], out["bw_expose_refutation"]
    print(f"Z-FLOOR cells (a>=bitlen)={zf['cells']} identity_failures={zf['identity_failures']}")
    print(
        f"Z-FLOOR control cells (a<bitlen)={zf['control_cells_a_below_bitlength']} "
        f"identity_failures={zf['control_identity_failures_below_bitlength']} "
        "(hypothesis necessary: this count must be > 0)"
    )
    print(f"Z-FLOOR run_structure_failures={zf['run_structure_failures']}")
    print(
        f"Z-FLOOR deep cells (d>=3)={zf['deep_cells_d_ge_3']} "
        f"floor_failures={zf['floor_failures_d_ge_3']} "
        f"min Z^+={zf['min_Z_plus_over_deep_cells']}"
    )
    print(f"Z-FLOOR -1 not in <3> mod 2^d for 3<=d<=32: {zf['minus_one_not_in_span_of_3']}")
    print(
        f"EXPOSURE-INERT cells={ei['cells']} bit_failures={ei['bit_identity_failures']} "
        f"budget_failures={ei['total_budget_failures']} "
        f"late_failures={ei['late_interval_nonzero_failures']}"
    )
    print(
        f"BW-EXPOSE late windows={bw['late_windows_tested']} "
        f"positive_charge={bw['windows_with_positive_diagonal_charge']}"
    )
    ok = (
        zf["identity_failures"] == 0
        and zf["control_identity_failures_below_bitlength"] > 0
        and zf["run_structure_failures"] == 0
        and zf["floor_failures_d_ge_3"] == 0
        and zf["minus_one_not_in_span_of_3"]
        and ei["bit_identity_failures"] == 0
        and ei["total_budget_failures"] == 0
        and ei["late_interval_nonzero_failures"] == 0
        and bw["windows_with_positive_diagonal_charge"] == 0
    )
    print("CONVERGE NEW RESULTS:", "ALL EXPECTED OUTCOMES MET" if ok else "FAILURE")
    with open(args.output, "w") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
    print("output:", args.output)
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
