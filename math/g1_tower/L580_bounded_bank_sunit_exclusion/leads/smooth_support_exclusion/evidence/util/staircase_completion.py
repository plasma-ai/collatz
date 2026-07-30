#!/usr/bin/env python3
"""Exact adversarial certificates for the near-critical staircase boundary.

The driver has three independent legs:

1. actual convergent completions (the least parity-cylinder representative)
   with globally recomputed pd/clearance/J data and the near-neutral
   E/bank/carry/cofactor columns;
2. arbitrary large cylinder lifts, showing that the word and its J displays
   impose no additional residue condition;
3. the explicit power-of-two-tail completion theorem on a small case, using
   a digit-lifted discrete logarithm base 2 modulo 3^O.

The theorem for arbitrary words is mathematical; the power-of-two completion
can have astronomically many bits, so only a small instance is executed.
Output destination is an argument and defaults beside this script.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import sys
from fractions import Fraction
from pathlib import Path

if hasattr(sys, "set_int_max_str_digits"):
    sys.set_int_max_str_digits(0)


def T(x: int) -> int:
    return (3 * x + 1) // 2 if x & 1 else x // 2


def v2(n: int) -> int:
    return (n & -n).bit_length() - 1


def ceil_dlog2_3(d: int) -> int:
    p = 3**d
    return (p - 1).bit_length()


def depths(d0: int, levels: int) -> list[int]:
    ds = [d0]
    for _ in range(levels):
        ds.append(ceil_dlog2_3(ds[-1]))
    return ds


def word_from_depths(ds: list[int]) -> list[int]:
    return [b for d in ds for b in ([1] * d + [0])]


def affine_constant(word: list[int]) -> tuple[int, int]:
    """Return (O,C) with T^N(x)=(3^O x+C)/2^N on this word."""
    O = C = 0
    for j, bit in enumerate(word):
        if bit:
            C = 3 * C + 2**j
            O += 1
    return O, C


def cylinder_residue(word: list[int]) -> tuple[int, int]:
    O, C = affine_constant(word)
    mod = 2 ** len(word)
    return (-C * pow(3**O, -1, mod)) % mod, mod


def replay(x: int, steps: int) -> tuple[list[int], list[int]]:
    xs, bits = [x], []
    for _ in range(steps):
        bits.append(x & 1)
        x = T(x)
        xs.append(x)
    return xs, bits


def least_positive_cylinder_member(word: list[int]) -> int:
    r, mod = cylinder_residue(word)
    return r if r > 0 else mod


def orbit_to_one(seed: int, cap: int = 4_000_000) -> list[int]:
    xs = [seed]
    x = seed
    while x != 1:
        x = T(x)
        xs.append(x)
        if len(xs) > cap:
            raise RuntimeError(f"orbit cap for seed bits={seed.bit_length()}")
    xs.extend([2, 1])
    return xs


def anchor_rows(xs: list[int]) -> list[dict[str, int | bool]]:
    a = [v2(x + 1) for x in xs]
    B = [3 * a[k] - 2 * k for k in range(len(xs))]
    suf, run = [0] * len(xs), -(10**100)
    for k in range(len(xs) - 1, -1, -1):
        run = max(run, B[k])
        suf[k] = run
    rows: list[dict[str, int | bool]] = []
    for k, x in enumerate(xs):
        if a[k] >= 1 and (k == 0 or a[k - 1] == 0):
            rows.append(
                {
                    "r": k,
                    "d": a[k],
                    "e": k + a[k],
                    "m": (x + 1) >> a[k],
                    "B": B[k],
                    "pd": B[k] == suf[k],
                }
            )
    for i, row in enumerate(rows):
        vals = [
            3 * int(z["d"]) - 2 * (int(z["r"]) - int(row["e"]))
            for z in rows[i + 1 :]
        ]
        row["Q"] = max([0, *vals])
    return rows


def integer_digest(n: int) -> str:
    raw = n.to_bytes((n.bit_length() + 7) // 8 or 1, "big")
    return hashlib.sha256(raw).hexdigest()


def discrete_log_two_mod_three_power(C: int, O: int) -> int:
    """e modulo phi(3^O) such that 2^e=C mod 3^O, by ternary lifting."""
    if O < 1 or C % 3 == 0:
        raise ValueError((C, O))
    e = 0 if C % 3 == 1 else 1
    # At stage k, e is correct mod 3^k and determined mod 2*3^(k-1).
    for k in range(1, O):
        step = 2 * 3 ** (k - 1)
        mod = 3 ** (k + 1)
        candidates = [
            e + t * step
            for t in range(3)
            if pow(2, e + t * step, mod) == C % mod
        ]
        if len(candidates) != 1:
            raise AssertionError((k, candidates))
        e = candidates[0]
    assert pow(2, e, 3**O) == C % 3**O
    return e


def complete_with_even_tail(word: list[int], extra_exponent: int = 100) -> dict:
    N, (O, C) = len(word), affine_constant(word)
    assert O >= 1 and C % 3
    phi = 2 * 3 ** (O - 1)
    e0 = discrete_log_two_mod_three_power(C, O)
    minimum = N + extra_exponent
    E = e0
    if E < minimum:
        E += ((minimum - E + phi - 1) // phi) * phi
    x = (2**E - C) // 3**O
    xs, got = replay(x, N)
    return {
        "N": N,
        "O": O,
        "C": C,
        "phi": phi,
        "e0": e0,
        "E": E,
        "tail_length": E - N,
        "seed_bits": x.bit_length(),
        "seed_sha256": integer_digest(x),
        "integral": (2**E - C) % 3**O == 0,
        "positive": x > 0,
        "word_exact": got == word,
        "affine_output_power_of_two": xs[-1] == 2 ** (E - N),
        "wrong_exponent_mutation_fires": (2 ** (E + 1) - C) % 3**O != 0,
    }


def actual_case(d0: int, levels: int) -> dict:
    ds = depths(d0, levels)
    word = word_from_depths(ds)
    seed = least_positive_cylinder_member(word)
    xs = orbit_to_one(seed)
    rows = anchor_rows(xs)
    scheduled = rows[: len(ds)]
    got = [int(r["d"]) for r in scheduled]
    windows = []
    cofactor = Fraction(1)
    all_ok = got == ds
    for i in range(len(ds) - 1):
        s, t = scheduled[i], scheduled[i + 1]
        d, dp = int(s["d"]), int(t["d"])
        m, mp = int(s["m"]), int(t["m"])
        g = int(t["r"]) - int(s["e"])
        Q = int(s["Q"])
        J = d - ((Q + 4) // 5)
        f = Fraction(3**d * m + 1, 3**d * m)
        cofactor *= f
        internal_mantissa_formula = all(
            ((xs[int(s["r"]) + q] + 1) >> (d - q)) == 3**q * m
            for q in range(J + 1)
        )
        row = {
            "i": i,
            "d": d,
            "dp": dp,
            "g": g,
            "Q": Q,
            "J": J,
            "pd_source": bool(s["pd"]),
            "pd_target": bool(t["pd"]),
            "score_decrease": int(t["B"]) < int(s["B"]),
            "Q_exact": Q == 3 * dp - 2,
            "J_lower_bound_exact": 85 * (J + 1) > 4 * d,
            "theorem_u": mp * 2 ** (dp + g) == 3**d * m + (2**g - 1),
            "bank_decreases": mp < m,
            "bank_ratio_below_four": m < 4 * mp,
            "carry_one": 2**g - 1 == 1,
            "coprime": math.gcd(m, mp) == 1,
            "internal_mantissa_formula": internal_mantissa_formula,
            "floor_mutation_changes_J": d - (Q // 5) != J,
            # Executed mutation: delete the +1 carry from THEOREM U's right
            # side and re-evaluate the mutated identity on this hop.
            "drop_plus_one_mutation_fires": mp * 2 ** (dp + g) != 3**d * m,
        }
        row["all"] = all(
            bool(row[k])
            for k in (
                "pd_source",
                "pd_target",
                "score_decrease",
                "Q_exact",
                "J_lower_bound_exact",
                "theorem_u",
                "bank_decreases",
                "bank_ratio_below_four",
                "carry_one",
                "coprime",
                "internal_mantissa_formula",
            )
        )
        all_ok &= bool(row["all"])
        windows.append(row)
    return {
        "d0": d0,
        "levels": levels,
        "depths": ds,
        "word_length": len(word),
        "seed_bits": seed.bit_length(),
        "seed_sha256": integer_digest(seed),
        "steps_to_one": len(xs) - 3,
        "realized_depths_exact": got == ds,
        "windows": windows,
        "sum_J": sum(int(w["J"]) for w in windows),
        "max_J": max([int(w["J"]) for w in windows], default=0),
        "sum_E": sum(int(w["g"]) for w in windows),
        "cofactor_product_num": cofactor.numerator,
        "cofactor_product_den": cofactor.denominator,
        "cofactor_product_below_2": cofactor < 2,
        "all": all_ok and cofactor < 2,
    }


def lift_case(d0: int, levels: int, lift: int) -> dict:
    ds = depths(d0, levels)
    word = word_from_depths(ds)
    r, mod = cylinder_residue(word)
    x = (r if r else mod) + lift * mod
    xs, got = replay(x, len(word))
    rows = anchor_rows(xs)
    scheduled = rows[: len(ds)]
    # This is a prefix/cylinder check only: no global pd assertion.
    f = Fraction(1)
    all_hops = True
    for i in range(len(ds) - 1):
        s, t = scheduled[i], scheduled[i + 1]
        d, dp = int(s["d"]), int(t["d"])
        m, mp = int(s["m"]), int(t["m"])
        g = int(t["r"]) - int(s["e"])
        f *= Fraction(3**d * m + 1, 3**d * m)
        all_hops &= (
            g == 1
            and mp * 2 ** (dp + 1) == 3**d * m + 1
            and mp < m < 4 * mp
        )
    _, bad = replay(x + 1, len(word))
    return {
        "d0": d0,
        "levels": levels,
        "lift": lift,
        "word_length": len(word),
        "seed_bits": x.bit_length(),
        "word_exact": got == word,
        "all_near_critical_hops": all_hops,
        "cofactor_num": f.numerator,
        "cofactor_den": f.denominator,
        "cofactor_minus_one_num": f.numerator - f.denominator,
        "cofactor_within_one_over_million": (
            (f.numerator - f.denominator) * 1_000_000 < f.denominator
        ),
        "wrong_residue_mutation_fires": bad != word,
    }


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--output", type=Path, default=None)
    args = ap.parse_args()
    out_path = args.output or Path(__file__).with_name(
        "staircase_completion_results.json"
    )

    # These exact least-cylinder completions were required to reach 1 in this
    # execution.  Failure is a red check, never silently skipped.
    actual = [
        actual_case(20, 1),
        actual_case(40, 1),
        actual_case(5, 7),
    ]
    lifts = [
        lift_case(20, 2, 10**12),
        lift_case(20, 2, 10**30),
    ]
    # O=3 is deliberately small: the general completion exponent is
    # exponential in O and the theorem, not brute-force bit allocation, is the
    # point.
    small_word = [1, 1, 1, 0]
    completion = complete_with_even_tail(small_word, extra_exponent=50)

    mutations = {
        "wrong_residue": sum(
            int(bool(x["wrong_residue_mutation_fires"])) for x in lifts
        ),
        "wrong_completion_exponent": int(
            bool(completion["wrong_exponent_mutation_fires"])
        ),
        "floor_for_ceiling": sum(
            int(bool(w["floor_mutation_changes_J"]))
            for c in actual
            for w in c["windows"]
        ),
    }
    mutations["drop_plus_one"] = sum(
        int(bool(w["drop_plus_one_mutation_fires"]))
        for c in actual
        for w in c["windows"]
    )

    checks = {
        "three_power_certificate": 3**17 < 2**27,
        "actual_completions_all": all(bool(c["all"]) for c in actual),
        "actual_family_has_positive_J": max(int(c["max_J"]) for c in actual) > 0,
        "actual_family_has_multi_event_stream": any(
            len(c["windows"]) >= 5 for c in actual
        ),
        "cylinder_lifts_exact": all(
            bool(x["word_exact"]) and bool(x["all_near_critical_hops"])
            for x in lifts
        ),
        "large_lift_cofactor_neutral": bool(
            lifts[-1]["cofactor_within_one_over_million"]
        ),
        "power_two_completion_exact": all(
            bool(completion[k])
            for k in ("integral", "positive", "word_exact", "affine_output_power_of_two")
        ),
        "all_mutations_fire": all(n > 0 for n in mutations.values()),
    }
    payload = {
        "all_pass": all(checks.values()),
        "arithmetic": "exact integers and Fraction only",
        "scope": (
            "Actual convergent completions certify global pd in the displayed "
            "finite cases. Cylinder lifts certify positional/coset redundancy "
            "but make no divergent-orbit claim. The general even-tail "
            "completion is the primitive-root lemma on the consuming "
            "obstruction record; one small instance (O = 3) is executed here "
            "because its exponent grows exponentially with odd count (an "
            "O = 13 instance is executed by independent_check.py)."
        ),
        "checks": checks,
        "mutations": mutations,
        "actual_completions": actual,
        "cylinder_lifts": lifts,
        "power_two_tail_completion": completion,
    }
    out_path.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n")
    for name, ok in checks.items():
        print(f"{'PASS' if ok else 'FAIL'}  {name}")
    for name, count in mutations.items():
        print(f"{'PASS' if count else 'FAIL'}  mutation:{name} fires={count}")
    for c in actual:
        print(
            "ACTUAL "
            f"d0={c['d0']} levels={c['levels']} "
            f"maxJ={c['max_J']} sumJ={c['sum_J']} "
            f"seed_bits={c['seed_bits']} steps={c['steps_to_one']}"
        )
    print(f"WROTE {out_path}")
    print("RESULT", "GREEN" if payload["all_pass"] else "RED")
    return 0 if payload["all_pass"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
