#!/usr/bin/env python3
"""Exact small-conductor probe for E4 gap G-A."""

from __future__ import annotations

import argparse
import json


def rep(z: int, modulus: int) -> int:
    r = z % modulus
    assert 1 <= r < modulus
    return r


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--min-conductor-exponent", type=int, required=True)
    ap.add_argument("--max-conductor-exponent", type=int, required=True)
    ap.add_argument("--max-window-length", type=int, required=True)
    args = ap.parse_args()
    assert 2 <= args.min_conductor_exponent <= args.max_conductor_exponent
    assert args.max_window_length >= 1

    rows = []
    total_k = 0
    total_windows = 0
    family_failures: list[dict[str, int]] = []
    sign_failures: list[dict[str, int]] = []
    carry_failures: list[dict[str, int]] = []
    window_failures: list[dict[str, int]] = []
    shift_mutation_witness: dict[str, int] | None = None
    carry_sign_mutation_witness: dict[str, int] | None = None

    for n in range(
        args.min_conductor_exponent,
        args.max_conductor_exponent + 1,
    ):
        q = 3**n
        period_k = 2 * 3 ** (n - 2)  # ord_{3^n}(8)
        half_order_2 = 3 ** (n - 1)
        inv2 = pow(2, -1, q)
        inv8 = pow(8, -1, q)

        primitive_sign_ok = pow(2, half_order_2, q) == q - 1
        values = []
        joint_values = []
        local_family_failures = 0
        local_sign_failures = 0
        local_carry_failures = 0

        for k in range(period_k):
            total_k += 1
            e = 3 * k + 1
            m_l561 = rep(inv2 * pow(inv8, k, q), q)
            m_joint = rep(pow(inv2, e, q), q)
            values.append(m_l561)
            joint_values.append(m_joint)
            if m_l561 != m_joint:
                local_family_failures += 1
                if len(family_failures) < 10:
                    family_failures.append(
                        {
                            "n": n,
                            "k": k,
                            "e": e,
                            "M": m_l561,
                            "joint": m_joint,
                        }
                    )

            signed = rep(-pow(inv2, e, q), q)
            shifted = rep(pow(inv2, e + half_order_2, q), q)
            if signed != shifted:
                local_sign_failures += 1
                if len(sign_failures) < 10:
                    sign_failures.append(
                        {
                            "n": n,
                            "e": e,
                            "signed": signed,
                            "shifted": shifted,
                        }
                    )

            two_e = 1 << e
            numerator = two_e * m_l561 - 1
            if numerator % q:
                local_carry_failures += 1
                if len(carry_failures) < 10:
                    carry_failures.append(
                        {"n": n, "k": k, "reason": 1}
                    )
            else:
                t = numerator // q
                if not (0 < t < two_e and (q * t + 1 == two_e * m_l561)):
                    local_carry_failures += 1
                    if len(carry_failures) < 10:
                        carry_failures.append(
                            {"n": n, "k": k, "reason": 2}
                        )
                if (
                    carry_sign_mutation_witness is None
                    and two_e * m_l561 != 1 - q * t
                ):
                    carry_sign_mutation_witness = {
                        "n": n,
                        "k": k,
                        "e": e,
                        "M": m_l561,
                        "t": t,
                    }

            if shift_mutation_witness is None:
                wrong_shift = rep(
                    pow(inv2, e + half_order_2 - 1, q), q
                )
                if wrong_shift != signed:
                    shift_mutation_witness = {
                        "n": n,
                        "e": e,
                        "correct_half_order": half_order_2,
                        "wrong_shift_value": wrong_shift,
                        "signed_value": signed,
                    }

        # Windows are cyclic in k.  Their minima agree termwise because the
        # two family descriptions agree; checking them separately prevents a
        # later indexing change from silently invalidating the map.
        max_len = min(args.max_window_length, period_k)
        for start in range(period_k):
            for length in range(1, max_len + 1):
                total_windows += 1
                ks = [(start + j) % period_k for j in range(length)]
                lhs = min(values[k] for k in ks)
                rhs = min(joint_values[k] for k in ks)
                if lhs != rhs and len(window_failures) < 10:
                    window_failures.append(
                        {
                            "n": n,
                            "start": start,
                            "length": length,
                            "lhs": lhs,
                            "rhs": rhs,
                        }
                    )

        rows.append(
            {
                "n": n,
                "modulus": q,
                "k_period": period_k,
                "two_half_order": half_order_2,
                "primitive_sign_ok": primitive_sign_ok,
                "family_failures": local_family_failures,
                "sign_failures": local_sign_failures,
                "carry_failures": local_carry_failures,
                "minimum_full_period": min(values),
                "all_representatives_below_modulus": all(
                    1 <= x < q for x in values
                ),
            }
        )

    result = {
        "bounds": {
            "min_conductor_exponent": args.min_conductor_exponent,
            "max_conductor_exponent": args.max_conductor_exponent,
            "max_window_length": args.max_window_length,
        },
        "checked_k": total_k,
        "checked_cyclic_windows": total_windows,
        "joint_family_failures": family_failures,
        "sign_shift_failures": sign_failures,
        "carry_duality_failures": carry_failures,
        "window_minimum_failures": window_failures,
        "rows": rows,
        "mutation_controls": {
            "half_order_minus_one_shift": shift_mutation_witness,
            "wrong_carry_sign": carry_sign_mutation_witness,
        },
        "scope_warning": (
            "No divergence-conditioned word-cut pinch was tested because "
            "the survey gives no finite predicate or inequality for it."
        ),
    }
    print(json.dumps(result, indent=2, sort_keys=True))

    assert not family_failures
    assert not sign_failures
    assert not carry_failures
    assert not window_failures
    assert all(row["primitive_sign_ok"] for row in rows)
    assert shift_mutation_witness is not None
    assert carry_sign_mutation_witness is not None


if __name__ == "__main__":
    main()
