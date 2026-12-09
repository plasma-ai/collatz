#!/usr/bin/env python3
# evidence: entry
"""Exact Bad_M(H) profiles and an executability audit of the first probe.

Canonical profiles computed
---------------------------
* 3-power face (L561's exact convention):
    M=3^n, s=8, u=2^{-1}, rho(j)=rep_M(u*s^{-j}),
    n=6,...,16 and 0<=j<2*3^(n-2).
* S-unit base rung singled out by the route:
    M=|2^19-3^12|=7153, s=2, u=13,
    rho(j)=rep_M(13*2^{-j}), 0<=j<1705.

For every profile, one byte per offset stores h(j)=ceil(log2 rho(j)).
This binary artifact determines every exact bad set at an integer height
threshold H by
    Bad_M(H) = {j : byte[j] <= H}.
The JSON table records exact cumulative cardinalities and SHA-256 pins.

On the 3-power face the values also expose an exact law: the sampled coset
is precisely the two classes 4 and 5 modulo 9.  Consequently, whenever
2^H < 3^n,
    |Bad_{3^n}(H)| = floor((2^H+5)/9) + floor((2^H+4)/9).
Thus the route's conductor-uniform polynomial-in-H bad-set law is false
under its meaningful uniform reading.

The route's one-sentence incidence subprobe still does not state H (or V),
the coset addresses attached to its three abstract schedules, or the
queried offset/window for each of the eight rung pairs.  The script records
those missing slots explicitly.  This separate fixed-V incidence predicate
therefore remains undefined; that interface failure is not a counterexample
to a subsequently quantified fixed-V statement.
"""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
from typing import Any


RUNGS = (
    (3, 2),
    (5, 3),
    (8, 5),
    (19, 12),
    (27, 17),
    (46, 29),
    (65, 41),
    (84, 53),
    (149, 94),
)


def ceil_log2(n: int) -> int:
    if n < 1:
        raise ValueError(n)
    return (n - 1).bit_length()


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as source:
        for block in iter(lambda: source.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def order_by_walk(base: int, modulus: int, cap: int | None = None) -> int:
    value = base % modulus
    order = 1
    while value != 1:
        value = value * base % modulus
        order += 1
        if cap is not None and order > cap:
            raise RuntimeError(("order cap", base, modulus, cap))
    return order


def descent(a_u: int, k_u: int, a_v: int, k_v: int) -> tuple[int, int]:
    """Return x,b in the certified Wronskian W=2^x*3^b."""

    x = b = 0
    while not (k_u == 1 and k_v == 1):
        if k_u > k_v:
            a_u, k_u = a_u - a_v, k_u - k_v
            b += k_v
        else:
            a_v, k_v = a_v - a_u, k_v - k_u
            x += a_u
        if min(k_u, k_v) < 1:
            raise AssertionError("invalid Stern-Brocot descent")
    if a_v != a_u + 1:
        raise AssertionError("descent base")
    return x + a_u, b


def profile(
    *,
    label: str,
    modulus: int,
    base: int,
    u: int,
    period: int,
    output_dir: Path,
    expected_residues_mod9: tuple[int, ...] | None = None,
) -> dict[str, Any]:
    """Compute the exact height byte at every canonical offset."""

    inverse_base = pow(base, -1, modulus)
    value = u % modulus
    if value == 0:
        raise ValueError(("u is not a unit", label))
    histogram = [0] * (ceil_log2(modulus - 1) + 1)
    minima: list[tuple[int, int]] = []
    minimum = modulus
    heights = bytearray(period)
    low_rows: list[dict[str, int]] = []
    residues_mod9: set[int] = set()
    for j in range(period):
        if not (1 <= value < modulus):
            raise AssertionError(("representative range", label, j, value))
        h = ceil_log2(value)
        residues_mod9.add(value % 9)
        heights[j] = h
        histogram[h] += 1
        if value < minimum:
            minimum = value
            minima = [(j, value)]
        elif value == minimum:
            minima.append((j, value))
        if value <= 64:
            low_rows.append({"offset": j, "value": value, "height": h})
        value = value * inverse_base % modulus
    if value != u % modulus:
        raise AssertionError(("period did not close", label, value, u % modulus))
    if (
        expected_residues_mod9 is not None
        and residues_mod9 != set(expected_residues_mod9)
    ):
        raise AssertionError(
            ("unexpected residue classes", label, sorted(residues_mod9))
        )

    path = output_dir / f"{label}_heights.bin"
    path.write_bytes(heights)
    cumulative = []
    running = 0
    for h, count in enumerate(histogram):
        running += count
        cumulative.append({"H": h, "cardinality": running})
    return {
        "label": label,
        "modulus": modulus,
        "base_s": base,
        "u": u % modulus,
        "period": period,
        "minimum": minimum,
        "argmin": [j for j, _ in minima],
        "values_at_most_64": low_rows,
        "height_histogram": histogram,
        "bad_set_cardinalities": cumulative,
        "residue_classes_mod9": sorted(residues_mod9),
        "height_bytes": str(path),
        "height_bytes_sha256": sha256(path),
        "exact_set_decoder": (
            "for integer H, Bad_M(H)={j in [0,period): "
            "height_bytes[j]<=H}"
        ),
    }


def rung_pair_table() -> list[dict[str, Any]]:
    rows = []
    for previous, current in zip(RUNGS, RUNGS[1:]):
        a1, k1 = previous
        a2, k2 = current
        determinant = a1 * k2 - a2 * k1
        if abs(determinant) != 1:
            raise AssertionError(("non-unimodular rung pair", previous, current))
        if a1 * k2 < a2 * k1:
            u, v = previous, current
        else:
            u, v = current, previous
        x, b = descent(u[0], u[1], v[0], v[1])
        rows.append(
            {
                "previous": previous,
                "current": current,
                "determinant": determinant,
                "wronskian_head": {"x": x, "b": b, "value": 2**x * 3**b},
                "queried_bad_set_face": (
                    "s_unit_7153" if current == (19, 12) else None
                ),
                "queried_offset": None,
                "incidence_decidable_from_live_contract": False,
            }
        )
    return rows


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=Path(__file__).with_name("output"),
    )
    args = parser.parse_args()
    args.output_dir.mkdir(parents=True, exist_ok=True)

    profiles = []
    for n in range(6, 17):
        modulus = 3**n
        period = 2 * 3 ** (n - 2)
        profiles.append(
            profile(
                label=f"three_power_n{n}",
                modulus=modulus,
                base=8,
                u=pow(2, -1, modulus),
                period=period,
                output_dir=args.output_dir,
                expected_residues_mod9=(4, 5),
            )
        )
        row = profiles[-1]
        print(
            f"profile n={n}: M={modulus} period={period} "
            f"min={row['minimum']} argmin={row['argmin']}",
            flush=True,
        )

    sunit_modulus = abs(2**19 - 3**12)
    sunit_order = order_by_walk(2, sunit_modulus, cap=10_000)
    sunit = profile(
        label="s_unit_7153",
        modulus=sunit_modulus,
        base=2,
        u=13,
        period=sunit_order,
        output_dir=args.output_dir,
    )
    profiles.append(sunit)
    print(
        f"profile S-unit: M={sunit_modulus} period={sunit_order} "
        f"min={sunit['minimum']} argmin={sunit['argmin']}",
        flush=True,
    )

    rung_rows = rung_pair_table()
    schedules = [
        {
            "name": "record_margin_backward_separation",
            "source_shape": "blocks i,i-1,...,1 followed by 2i even zeros",
            "coset_address_sequence_in_live_contract": None,
        },
        {
            "name": "record_margin_forward_separation",
            "source_shape": "alternating deep blocks and depth-1 blocks",
            "coset_address_sequence_in_live_contract": None,
        },
        {
            "name": "escape",
            "source_shape": "d_n=n+2 (the dlog route's named escape schedule)",
            "coset_address_sequence_in_live_contract": None,
        },
    ]

    formula_rows = []
    for row in profiles[:-1]:
        for bad_row in row["bad_set_cardinalities"]:
            height = bad_row["H"]
            cutoff = 1 << height
            if cutoff < row["modulus"]:
                expected = (cutoff + 5) // 9 + (cutoff + 4) // 9
                formula_rows.append(
                    {
                        "label": row["label"],
                        "H": height,
                        "computed": bad_row["cardinality"],
                        "formula": expected,
                        "match": bad_row["cardinality"] == expected,
                    }
                )

    order_shadow = all(
        pow(8, 2 * 3 ** (n - 2), 3**n) == 1
        and (
            n == 2
            or pow(8, 2 * 3 ** (n - 3), 3**n) != 1
        )
        for n in range(2, 17)
    )

    checks = {
        "all_3power_profiles_complete": len(profiles) == 12,
        "LTE_order_formula_finite_shadow_n2_to_n16": order_shadow,
        "3power_sampled_coset_is_exactly_4_or_5_mod9": all(
            row["residue_classes_mod9"] == [4, 5]
            for row in profiles[:-1]
        ),
        "3power_badset_exact_formula_on_computed_domain": (
            bool(formula_rows) and all(row["match"] for row in formula_rows)
        ),
        "L561_unique_minimum_4_reproduced_n6_to_n16": all(
            row["minimum"] == 4
            and row["argmin"] == [row["period"] - 1]
            for row in profiles[:-1]
        ),
        "Sunit_period_1705": sunit_order == 1705,
        "Sunit_pole_1_at_offset_370": (
            sunit["minimum"] == 1 and sunit["argmin"] == [370]
        ),
        "eight_rung_pairs_reconstructed": (
            len(rung_rows) == 8
            and all(abs(row["determinant"]) == 1 for row in rung_rows)
        ),
        "three_named_schedules_located": len(schedules) == 3,
        "incidence_contract_complete": False,
    }
    missing_slots = [
        "the threshold H (or fixed V) at which incidence is to be tested",
        "a coset-address sequence for each of the three abstract schedules",
        "the queried offset/window and conductor face for each rung pair",
        "a quantifier saying whether avoidance is pointwise, windowed, or eventual",
    ]
    payload = {
        "all_computations_pass": all(
            value for key, value in checks.items()
            if key != "incidence_contract_complete"
        ),
        "verdict": (
            "NO-GO for the conductor-uniform polynomial bad-set law on "
            "the 3-power face; the separate schedule-incidence predicate "
            "is under-specified"
        ),
        "verdict_scope": (
            "the exact formula refutes the uniform polynomial cardinality "
            "clause; missing schedule slots prevent a verdict on any later "
            "fully quantified fixed-V avoidance statement"
        ),
        "arithmetic": "exact integer arithmetic; one byte per exact height",
        "checks": checks,
        "missing_contract_slots": missing_slots,
        "profiles": profiles,
        "three_power_badset_law": {
            "sampled_coset": (
                "rep_{3^n}(2^{-1}*8^{-j}) ranges exactly over positive "
                "residues congruent to 4 or 5 modulo 9"
            ),
            "formula_domain": "integer H with 2^H < 3^n",
            "formula": (
                "|Bad_{3^n}(H)|=floor((2^H+5)/9)"
                "+floor((2^H+4)/9)"
            ),
            "computed_formula_checks": formula_rows,
            "uniform_consequence": (
                "the count is at least 2^(H+1)/9-1, so no fixed finite "
                "c0,p can bound it by c0*H^p uniformly in n and H"
            ),
            "proof_dependency": (
                "LTE gives ord_{3^n}(8)=2*3^(n-2); <8> is exactly "
                "{r:r=+/-1 mod 9}; multiplication by 2^(-1)=5 mod 9 "
                "gives the classes 4 and 5"
            ),
        },
        "three_schedules": schedules,
        "eight_rung_pairs": rung_rows,
        "unavoidable_heads": {
            "3power": (
                "for every n=6..16, offset P_n-1 lies in Bad_{3^n}(2) "
                "with representative 4"
            ),
            "sunit": (
                "offset 370 lies in Bad_7153(0) with representative 1"
            ),
            "reading": (
                "nonempty bad sets do not decide walk incidence without "
                "the omitted address sequences"
            ),
        },
    }
    json_path = args.output_dir / "probe_results.json"
    json_path.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n")
    for name, good in sorted(checks.items()):
        status = "PASS" if good else ("UNDEFINED" if name == "incidence_contract_complete" else "FAIL")
        print(f"{status}  {name}")
    print(payload["verdict"])
    print(f"wrote {json_path}")
    # The driver exits 0 because the stated product is the exact profiles plus
    # the successfully detected contract defect.
    return 0 if payload["all_computations_pass"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
