#!/usr/bin/env python3
"""Independent exact-integer verifier and wall attack for pinned L597.

The author's two drivers use Python's modular-inverse primitive and replay
shortcut T forward.  This verifier instead:

* obtains every inverse from an explicit extended-Euclidean certificate;
* certifies the claimed hop by running the odd segment *backwards* from the
  landing anchor;
* separately constructs a fixed-coset family whose novelty is 3, exposing the
  quantifier overhang in L597's ``WHAT IT WALLS`` paragraph; and
* exercises the standing boundary seeds 2^N-1, 2^N-3, 2^N-5 through the
  closed-form anchor identity.

All arithmetic is exact.  Every loop is bounded by a command-line argument.
The mutations are expected-red controls; each prints its first failing input.
"""

from __future__ import annotations

import argparse
import json
from fractions import Fraction
from math import gcd


MUTATIONS = (
    "wrong_residue",
    "skip_parity",
    "cofactor_plus_two",
    "drop_carry",
    "deny_coset_force",
)


def egcd(a: int, b: int) -> tuple[int, int, int]:
    """Return (g,x,y) with ax+by=g, using Euclid rather than pow inverse."""
    old_r, r = a, b
    old_s, s = 1, 0
    old_t, t = 0, 1
    while r:
        q = old_r // r
        old_r, r = r, old_r - q * r
        old_s, s = s, old_s - q * s
        old_t, t = t, old_t - q * t
    return old_r, old_s, old_t


def inverse_with_certificate(a: int, modulus: int) -> tuple[int, int, int]:
    g, x, y = egcd(a, modulus)
    if g != 1:
        raise AssertionError(("nonunit", a, modulus, g))
    if a * x + modulus * y != 1:
        raise AssertionError(("bad_bezout", a, modulus, x, y))
    return x % modulus, x, y


def v2(n: int) -> int:
    if n <= 0:
        raise ValueError("v2 expects a positive integer")
    return (n & -n).bit_length() - 1


def correct_gap(d: int) -> int:
    for g in (2, 3, 4):
        if (d + g) % 3 == 0:
            return g
    raise AssertionError(("no_gap", d))


def build_saturated(d: int, mutate: str | None) -> dict[str, int]:
    g = correct_gap(d)
    if mutate == "wrong_residue":
        g = {2: 3, 3: 4, 4: 2}[g]
    numerator = 5 * d + 2 * g
    if numerator % 3:
        raise AssertionError(("integrality", d, g, numerator))
    dp = numerator // 3
    A = dp + g
    q = 3**d
    inv, bezout_x, bezout_y = inverse_with_certificate(2**A, q)
    b = inv
    if b % 2 == 0 and mutate != "skip_parity":
        b += q
    if b % 2 == 0:
        raise AssertionError(("odd_representative", d, g, inv, b))
    numerator_a = 2**A * b - 1
    if numerator_a % q:
        raise AssertionError(("a_integrality", d, numerator_a, q))
    a = numerator_a // q
    carry = 2**g - 1
    cofactor = carry + 2 if mutate == "cofactor_plus_two" else carry
    m, mp = cofactor * a, cofactor * b
    return {
        "d": d,
        "g": g,
        "dp": dp,
        "A": A,
        "q": q,
        "b": b,
        "a": a,
        "m": m,
        "mp": mp,
        "carry": carry,
        "cofactor": cofactor,
        "bezout_x": bezout_x,
        "bezout_y": bezout_y,
    }


def backward_replay(row: dict[str, int]) -> tuple[bool, str]:
    """Reverse g even moves and d odd moves from the claimed next anchor."""
    d, g, dp = row["d"], row["g"], row["dp"]
    source = 2**d * row["m"] - 1
    landing = 2**dp * row["mp"] - 1
    current = landing * 2**g
    if v2(current) != g:
        return False, "gap"
    for reverse_index in range(d):
        numerator = 2 * current - 1
        if numerator % 3:
            return False, f"reverse_divisibility:{reverse_index}"
        current = numerator // 3
        if current % 2 != 1:
            return False, f"reverse_parity:{reverse_index}"
    if current != source:
        return False, "source"
    return True, "ok"


def check_saturated_row(d: int, mutate: str | None) -> dict[str, int]:
    row = build_saturated(d, mutate)
    g, dp, A = row["g"], row["dp"], row["A"]
    a, b, m, mp = row["a"], row["b"], row["m"], row["mp"]
    carry = row["carry"]
    checks = {
        "gap_choice": g in (2, 3, 4) and (d + g) % 3 == 0,
        "slot_identity": 3 * dp == 5 * d + 2 * g
        and 3 * A == 5 * (d + g),
        "odd_representative": 1 <= b < 2 * row["q"]
        and b % 2 == 1
        and (2**A * b - 1) % row["q"] == 0,
        "positive_odd_slots": a > 0
        and a % 2 == 1
        and m % 2 == 1
        and mp % 2 == 1,
        "bezout_certificate": 2**A * row["bezout_x"]
        + row["q"] * row["bezout_y"]
        == 1,
        "hop_identity": mp * 2**A == row["q"] * m + carry,
        "saturation": gcd(m, mp) == carry,
        "coprime_reduction": gcd(a, b) == 1,
        "flat": 5 * d + 2 * g - 3 * dp == 0,
        "reset": 3 * dp - 2 * g == 5 * d,
        "bank_drop": mp < m,
        "payment": Fraction(carry, gcd(m, mp))
        * max(Fraction(1), Fraction(mp, m))
        == 1,
    }
    replay_ok, replay_site = backward_replay(row)
    checks["backward_replay"] = replay_ok
    failed = [name for name, ok in checks.items() if not ok]
    if failed:
        raise AssertionError(
            (
                "saturated_row",
                d,
                failed,
                replay_site,
                {k: row[k] for k in ("g", "dp", "a", "b", "m", "mp")},
            )
        )
    return row


def fixed_coset_novelty_row(D: int, mutate: str | None) -> dict[str, int]:
    """A genuine d=1,g=2 hop in m=7 (mod 24), with landing depth D.

    Solve 9t+3 = 2^(D-1) (mod 2^D).  Then m=24t+7 gives

        T(2m-1) = 3m-1 = 4(18t+5),

    so the gap is exactly 2 and the landing 18t+5 has depth exactly D.
    Since m=1 (mod 3), the carry-3 cofactor cannot divide both mantissas:
    the novelty is exactly 3, not 1.
    """
    modulus = 2**D
    inv9, _, _ = inverse_with_certificate(9, modulus)
    t = ((2 ** (D - 1) - 3) * inv9) % modulus
    m = 24 * t + 7
    source = 2 * m - 1
    after_odd = 3 * m - 1
    g = v2(after_odd)
    landing = after_odd // 2**g
    dp = v2(landing + 1)
    mp = (landing + 1) // 2**dp
    novelty = 3 // gcd(m, mp)
    payment = Fraction(novelty) * max(Fraction(1), Fraction(mp, m))
    expected = 1 if mutate == "deny_coset_force" else 3
    checks = {
        "fixed_source_coset": m % 24 == 7,
        "source_depth": v2(source + 1) == 1,
        "exact_gap": g == 2,
        "landing_depth": dp == D,
        "landing_mantissa_odd": mp % 2 == 1,
        "hop_identity": mp * 2 ** (dp + 2) == 3 * m + 3,
        "coprime": gcd(m, mp) == 1,
        "bank_factor_one": mp < m,
        "payment_three": payment == 3,
        "novelty_forced": novelty == expected,
    }
    failed = [name for name, ok in checks.items() if not ok]
    if failed:
        raise AssertionError(
            (
                "fixed_coset",
                D,
                failed,
                {"t": t, "m": m, "mp": mp, "novelty": novelty},
            )
        )
    return {
        "D": D,
        "t": t,
        "m": m,
        "mp": mp,
        "novelty": novelty,
        "payment": int(payment),
        "reset_entry": 3 * D - 4,
    }


def boundary_hop(N: int, offset: int, mutate: str | None) -> dict[str, int]:
    x = 2**N - offset
    d = v2(x + 1)
    m = (x + 1) // 2**d
    after_odd = 3**d * m - 1
    g = v2(after_odd)
    landing = after_odd // 2**g
    dp = v2(landing + 1)
    mp = (landing + 1) // 2**dp
    carry = 0 if mutate == "drop_carry" else 2**g - 1
    checks = {
        "anchor_slots": d >= 1 and m % 2 == 1 and dp >= 1 and mp % 2 == 1,
        "closed_hop": mp * 2 ** (dp + g) == 3**d * m + carry,
        "cofactor_divides_carry": (2**g - 1) % gcd(m, mp) == 0,
    }
    failed = [name for name, ok in checks.items() if not ok]
    if failed:
        raise AssertionError(
            (
                "boundary",
                N,
                offset,
                failed,
                {
                    "d": d,
                    "m": m,
                    "g": g,
                    "dp": dp,
                    "mp": mp,
                    "actual_carry": 2**g - 1,
                    "used_carry": carry,
                },
            )
        )
    return {"N": N, "offset": offset, "d": d, "g": g, "dp": dp}


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--d-max", type=int, default=500)
    parser.add_argument("--coset-D-max", type=int, default=500)
    parser.add_argument("--boundary-N", type=int, nargs="+", default=[50, 100, 500])
    parser.add_argument("--mutate", choices=MUTATIONS)
    args = parser.parse_args()
    if args.d_max < 1 or args.coset_D_max < 2:
        parser.error("--d-max must be >=1 and --coset-D-max must be >=2")
    if not args.boundary_N or min(args.boundary_N) < 4:
        parser.error("--boundary-N entries must all be >=4")

    failures: list[object] = []
    saturated: list[dict[str, int]] = []
    coset_rows: list[dict[str, int]] = []
    boundary_rows: list[dict[str, int]] = []

    try:
        for d in range(1, args.d_max + 1):
            saturated.append(check_saturated_row(d, args.mutate))
    except AssertionError as exc:
        failures.append(exc.args[0])

    if not failures:
        try:
            for D in range(2, args.coset_D_max + 1):
                coset_rows.append(fixed_coset_novelty_row(D, args.mutate))
        except AssertionError as exc:
            failures.append(exc.args[0])

    if not failures:
        try:
            for N in args.boundary_N:
                for offset in (1, 3, 5):
                    boundary_rows.append(boundary_hop(N, offset, args.mutate))
        except AssertionError as exc:
            failures.append(exc.args[0])

    payload = {
        "arithmetic": "exact integers only",
        "bounds": {
            "d_max": args.d_max,
            "coset_D_max": args.coset_D_max,
            "boundary_N": args.boundary_N,
        },
        "disjointness": (
            "extended-Euclid inverse certificates plus backward odd-run "
            "inversion; author uses pow inverse plus forward shortcut replay"
        ),
        "saturated_rows_checked": len(saturated),
        "saturated_gap_counts": {
            str(g): sum(row["g"] == g for row in saturated) for g in (2, 3, 4)
        },
        "saturated_reset_range": (
            [5, 5 * len(saturated)] if saturated else []
        ),
        "fixed_coset_counterexample": {
            "description": (
                "d=1, g=2, m=7 mod 24; one adaptive landing-depth coset "
                "for each D; gcd(m,m')=1 and novelty=3 at reset 3D-4"
            ),
            "rows_checked": len(coset_rows),
            "all_novelty_three": bool(coset_rows)
            and all(row["novelty"] == 3 for row in coset_rows),
            "first": coset_rows[0] if coset_rows else None,
            "last": coset_rows[-1] if coset_rows else None,
        },
        "standing_boundary_hops_checked": len(boundary_rows),
        "boundary_samples": boundary_rows,
        "mutation": args.mutate,
        "failures": failures,
    }
    print(json.dumps(payload, indent=2, sort_keys=True))
    if failures:
        print("VERIFIER RESULT RED")
        return 1
    print("VERIFIER RESULT GREEN")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
