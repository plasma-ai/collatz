#!/usr/bin/env python3
"""Self-contained deterministic FD-1 evidence driver (stdlib only).

The million-state `(27,17)` engine is kept in this directory as `engine.py`.
This driver fixes every range, checks the registered aggregate figures, adds
an independent exact `(19,12)` witness battery, and exits nonzero on any
discrepancy.
"""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent


def base_rung_check() -> dict[str, object]:
    d, dp, p = 7153, 13, 1705
    inv = pow(dp, -1, d)

    orbit: list[int] = []
    hlog: dict[int, int] = {}
    x = inv
    for off in range(p):
        orbit.append(x)
        hlog[x] = off
        x = 2 * x % d
    assert x == inv and len(hlog) == p
    witnesses = ((25, 261), (47, 1690), (73, 779), (75, 973))
    assert [(y, hlog[y]) for y, _ in witnesses] == list(witnesses)

    # (label w, licensed t residue mod 5), exactly as registered in report 01.
    design = ((1, 0), (3, 4), (9, 3), (13, 3), (27, 3))
    cover = bytearray(p)
    rows: list[dict[str, int]] = []
    for w, a in design:
        base = hlog[w * inv % d]
        target = (base + a) % 5
        rows.append({"w": w, "t_class": a, "base_offset": base, "target_class": target})
        for t in range(a, p, 5):
            cover[(base + t) % p] += 1
    assert set(row["target_class"] for row in rows) == set(range(5))
    assert set(cover) == {1} and cover.count(1) == p

    served: list[dict[str, object]] = []
    for y, off in witnesses:
        hits = []
        for row in rows:
            t = (off - row["base_offset"]) % p
            if t % 5 == row["t_class"]:
                hits.append({"w": row["w"], "t": t})
        assert len(hits) == 1
        served.append({"value": y, "offset": off, "serving": hits[0]})

    mutated = bytearray(p)
    for row in rows:
        if row["target_class"] == 4:
            continue
        for t in range(row["t_class"], p, 5):
            mutated[(row["base_offset"] + t) % p] = 1
    uncovered = [off for off, hit in enumerate(mutated) if not hit]
    assert len(uncovered) == p // 5 and {off % 5 for off in uncovered} == {4}
    mutation_missed = [y for y, off in witnesses if not mutated[off]]
    assert mutation_missed == [73]

    # The split/merged controls make the explicit sigma atom observable.
    h0 = {pow(2, t, d) for t in range(p)}
    assert d - 1 not in h0
    assert pow(2, 6, 13) == -1 % 13
    return {
        "rung": {"A": 19, "K": 12, "D": d, "D_prev": dp, "P": p},
        "design": rows,
        "cover_multiplicity": {"1": p},
        "witnesses": served,
        "mutation_uncovered": len(uncovered),
        "mutation_uncovered_class_mod5": 4,
        "mutation_missed_witness_values": mutation_missed,
        "sigma_controls": {
            "minus_one_outside_subgroup_mod7153": True,
            "two_to_6_is_minus_one_mod13": True,
        },
    }


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--certificate", type=Path)
    args = ap.parse_args()
    with tempfile.TemporaryDirectory(prefix="fd1-") as td:
        raw = Path(td) / "cover.json"
        cp = subprocess.run(
            [
                sys.executable,
                str(HERE / "engine.py"),
                "--output",
                str(raw),
                "--max-offsets",
                "1001141",
                "--v-min",
                "12",
                "--v-max",
                "20",
            ],
            check=True,
            text=True,
            capture_output=True,
        )
        cover = json.loads(raw.read_text())

    assert cover["verdict"] == "SURVIVED"
    assert cover["rung"]["P"] == 1_001_140
    assert cover["rung"]["index"] == 4 and len(cover["rows"]) == 4
    assert all(row["cover_multiplicity"] == {"1": 1_001_140} for row in cover["rows"])
    unique_heads = sum(row["zone_ii_heads_by_v"]["12"] for row in cover["rows"])
    missed_heads = sum(row["unlicensed_heads_by_v"]["12"] for row in cover["rows"])
    mutation_missed_heads = sum(
        row["mutation_unlicensed_heads_by_v"]["12"] for row in cover["rows"]
    )
    assert unique_heads == 475 and missed_heads == 0 and mutation_missed_heads > 0
    base = base_rung_check()

    certificate = {
        "probe": "FD-1 non-lift congruence cover",
        "arithmetic": "exact Python integers",
        "bounds": {"max_offsets": 1_001_141, "v_min": 12, "v_max": 20},
        "rung_27_17": cover,
        "rung_19_12": base,
        "registered_figures": {
            "full_period_partition_all_four_cosets": True,
            "partition_multiplicity": 1,
            "unique_zone_ii_heads_v_ge_12": unique_heads,
            "unlicensed_zone_ii_heads": missed_heads,
            "mutation_missed_zone_ii_heads": mutation_missed_heads,
            "base_witnesses_licensed": 4,
        },
        "verdict": "SURVIVED_PROBE",
    }
    payload = json.dumps(certificate, indent=2, sort_keys=True) + "\n"
    if args.certificate:
        args.certificate.write_text(payload)
    print(cp.stdout, end="")
    print(
        "FD1 figures: cosets=4 P=1001140 multiplicity=1 "
        f"heads={unique_heads} missed={missed_heads} "
        f"mutation_missed={mutation_missed_heads}; base_witnesses=4/4"
    )
    print("ALL CHECKS PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

