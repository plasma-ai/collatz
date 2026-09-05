#!/usr/bin/env python3
"""Exact Q-2 Probe B: forward-anchor attribution of recorded deep heads.

For each pre-registered witness y, this exhausts the finite forward anchor
family eta*q*3^gamma (eta=+-1, q in Q_k, 0<=gamma<K_k) and tests whether
y/anchor lies in the diagonal subgroup <2>.  Membership is the generalized
CRT predicate used by the finite-alphabet evidence; it checks both all local
subgroup conditions and compatibility of the local dlogs.

Finite bounds are the seven WITNESSES below and at most
2*|Q_k|*K_k <= 4400 parameter triples per witness.  Use run.sh's wall-clock
timeout as the command-line bound.
"""

from __future__ import annotations

import argparse
import json
import math
import sys
from pathlib import Path

import membership_engine as me


SPINE = [
    (3, 2),
    (5, 3),
    (8, 5),
    (19, 12),
    (27, 17),
    (46, 29),
    (65, 41),
    (84, 53),
    (149, 94),
    (233, 147),
    (317, 200),
]

WITNESSES = [
    ((46, 29), 7, "zone_ii_statement recorded deep witness"),
    ((65, 41), 7, "zone_ii_statement recorded deep witness"),
    ((84, 53), 7, "zone_ii_statement recorded deep witness"),
    ((149, 94), 11, "zone_ii_statement recorded deep witness"),
    ((149, 94), 463, "P-2 plus nonanchor census root"),
    ((233, 147), 4571, "P-2 plus nonanchor census root"),
    ((317, 200), 17787, "P-2 plus nonanchor census root"),
]


def conductor(pair: tuple[int, int]) -> int:
    a, k = pair
    return abs(2**a - 3**k)


def q_inventory(k: int) -> list[int]:
    answer = {1}
    answer.update(conductor(SPINE[i]) for i in range(1, k) if conductor(SPINE[i]) > 1)
    for i in range(1, k + 1):
        a, n = SPINE[i]
        ap, np = SPINE[i - 1]
        e = abs(2 ** (a - ap) - 3 ** (n - np))
        if e > 1:
            answer.add(e)
    return sorted(answer)


def rung_factors(pair: tuple[int, int]) -> dict[int, int]:
    for a, k, fac, _standing in me.RUNGS:
        if (a, k) == pair:
            return fac
    raise AssertionError(f"missing factorization for {pair}")


def anchor_attribution(
    pair: tuple[int, int], y: int, parts
) -> dict:
    a, kappa = pair
    d = conductor(pair)
    assert math.gcd(y, d) == 1
    k = SPINE.index(pair)
    qs = q_inventory(k)
    matches: list[dict] = []
    matching_parameters = 0
    tested = 0
    distinct_residues: set[int] = set()
    matching_residues: set[int] = set()
    for eta in (1, -1):
        for q in qs:
            if math.gcd(q, d) != 1:
                continue
            for gamma in range(kappa):
                anchor = eta * q * pow(3, gamma, d) % d
                distinct_residues.add(anchor)
                tested += 1
                ratio = y * pow(anchor, -1, d) % d
                if me.diagonal_member(ratio, parts):
                    matching_parameters += 1
                    matching_residues.add(anchor)
                    if len(matches) < 32:
                        matches.append(
                            {
                                "eta": eta,
                                "q": q,
                                "gamma": gamma,
                                "anchor_residue": anchor,
                                "ratio_y_over_anchor": ratio,
                                "ratio_in_2_subgroup": True,
                            }
                        )
    return {
        "rung": list(pair),
        "D": d,
        "y": y,
        "Q_k": qs,
        "tested_parameter_triples": tested,
        "distinct_anchor_residues": len(distinct_residues),
        "matching_distinct_anchor_residues": len(matching_residues),
        "matching_parameter_triples": matching_parameters,
        "matching_parameter_rows_truncated_at": 32,
        "first_matching_rows": matches,
        "attribution": "anchored" if matching_residues else "anchor-empty",
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()

    parts_by_rung = {}
    for pair, _y, _kind in WITNESSES:
        if pair not in parts_by_rung:
            fac = rung_factors(pair)
            d = conductor(pair)
            assert me.product(fac) == d
            parts_by_rung[pair] = me.components(fac)

    rows = []
    for pair, y, kind in WITNESSES:
        row = anchor_attribution(pair, y, parts_by_rung[pair])
        row["witness_kind"] = kind
        rows.append(row)

    # Pre-registered mutation/control: 1,3,9 are literal q=1 anchors and
    # therefore must attribute to anchored cosets at every tested rung.
    controls = []
    for pair in sorted(parts_by_rung, key=SPINE.index):
        for y in (1, 3, 9):
            row = anchor_attribution(pair, y, parts_by_rung[pair])
            assert row["attribution"] == "anchored"
            controls.append(
                {
                    "rung": list(pair),
                    "y": y,
                    "attribution": row["attribution"],
                    "first_match": row["first_matching_rows"][0],
                }
            )

    # At the three Probe-A rungs, reconstruct the primary quotient labels
    # and assert that its complete per-coset forward flag agrees with this
    # independent generalized-CRT attribution.
    a_dir = Path(__file__).resolve().parent.parent / "q2_probe_a"
    sys.path.insert(0, str(a_dir))
    import probe as probe_a  # type: ignore

    a_result = json.loads((a_dir / "result.json").read_text())
    crosschecks = []
    for row in rows:
        pair = tuple(row["rung"])
        if pair not in probe_a.TARGET_FACTORS:
            continue
        group = probe_a.build_quotient(*pair, probe_a.TARGET_FACTORS[pair])
        label = list(group["label"](row["y"]))
        a_rung = next(x for x in a_result["rungs"] if x["rung"] == list(pair))
        a_coset = next(x for x in a_rung["cosets"] if x["label"] == label)
        expected = row["attribution"] == "anchored"
        assert a_coset["forward_anchor"] == expected
        crosschecks.append(
            {
                "rung": list(pair),
                "y": row["y"],
                "quotient_label": label,
                "probe_A_forward_flag": a_coset["forward_anchor"],
                "probe_B_membership_flag": expected,
                "E9_distance": a_coset["E9_distance"],
                "match": True,
            }
        )

    anchored = sum(row["attribution"] == "anchored" for row in rows)
    empty = len(rows) - anchored
    result = {
        "status": "PASS",
        "scope": {
            "witnesses": len(rows),
            "max_anchor_parameter_triples_per_witness": max(
                row["tested_parameter_triples"] for row in rows
            ),
            "anchor_family":
                "eta*q*3^gamma, eta=+-1, q in Q_k, 0<=gamma<K_k",
        },
        "summary": {"anchored": anchored, "anchor_empty": empty},
        "witnesses": rows,
        "zone_I_controls": controls,
        "probe_A_label_crosschecks": crosschecks,
    }
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(f"Q-2 PROBE B PASS: anchored={anchored}, anchor-empty={empty}")
    for row in rows:
        print(
            f"rung {tuple(row['rung'])} y={row['y']} "
            f"({row['witness_kind']}): {row['attribution']}; "
            f"matching anchor residues={row['matching_distinct_anchor_residues']} "
            f"of {row['distinct_anchor_residues']}"
        )
    print(f"Zone-I controls: {len(controls)}/{len(controls)} anchored")
    print(f"Probe-A label crosschecks: {len(crosschecks)}/{len(crosschecks)} match")
    print(f"wrote {args.output}")


if __name__ == "__main__":
    main()
