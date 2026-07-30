#!/usr/bin/env python3
"""Exact Python reconstruction of every modular in-window survivor."""
from __future__ import annotations

import argparse
import csv
import json
from pathlib import Path

CF = [1, 1, 1, 2, 2, 3, 1, 5, 2, 23, 2, 2, 1]


def convergents() -> list[tuple[int, int]]:
    out: list[tuple[int, int]] = []
    pm2, pm1, qm2, qm1 = 0, 1, 1, 0
    for a in CF:
        p, q = a * pm1 + pm2, a * qm1 + qm2
        out.append((p, q))
        pm2, pm1, qm2, qm1 = pm1, p, qm1, q
    return out


def standard_word(j: int) -> tuple[int, ...]:
    a, b = (1,), (2,)
    if j == 0:
        return a
    if j == 1:
        return b
    for k in range(2, j + 1):
        a, b = b, b * CF[k] + a
    return b


def rho(word: tuple[int, ...] | list[int]) -> int:
    height = 0
    total = 0
    for e in word:
        if e < 1:
            raise AssertionError("nonpositive letter")
        total = 3 * total + (1 << height)
        height += e
    return total


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", required=True, type=Path)
    args = parser.parse_args()
    out = args.out
    raw = json.loads((out / "census_raw.json").read_text())
    conv = convergents()

    total_checked = 0
    total_equalities = 0
    for cell in raw["cells"]:
        j = int(cell["j"])
        p, q = conv[j]
        word = standard_word(j)
        assert len(word) == q and sum(word) == p
        base = rho(word)
        heights = [0]
        for e in word:
            heights.append(heights[-1] + e)
        dj = (1 << p) - 3**q
        assert dj > 0
        modulus = int(cell["modulus_abs_D_r"])

        rows: list[dict[str, str | int]] = []
        with (out / f"survivors_raw_j{j}.tsv").open(newline="") as fh:
            for rec in csv.DictReader(fh, delimiter="\t"):
                ss = [int(rec[f"s{k}"]) for k in (1, 2, 3)]
                cc = [int(rec[f"c{k}"]) for k in (1, 2, 3)]
                moved = list(word)
                for s, c in zip(ss, cc):
                    moved[s - 1] += c
                    moved[s] -= c
                direct = rho(moved)
                formula = base
                for s, c in zip(ss, cc):
                    term = 3 ** (q - 1 - s) * (1 << heights[s])
                    formula += term if c == 1 else -(term // 2)
                assert direct == formula
                assert direct % modulus == int(rec["rho_mod"])
                x = int(rec["x"])
                assert (x * dj - direct) % modulus == 0
                equality = int(direct == x * dj)
                total_checked += 1
                total_equalities += equality
                row: dict[str, str | int] = dict(rec)
                row["rho_prime"] = str(direct)
                row["equality"] = equality
                rows.append(row)

        assert len(rows) == int(cell["in_window_survivors"])
        fieldnames = [
            "j", "r", "s1", "s2", "s3", "c1", "c2", "c3",
            "gap12", "gap23", "x", "rho_mod", "rho_prime", "equality",
        ]
        with (out / f"survivors_j{j}.tsv").open("w", newline="") as fh:
            writer = csv.DictWriter(fh, fieldnames=fieldnames, delimiter="\t")
            writer.writeheader()
            writer.writerows(rows)
        eq = sum(int(row["equality"]) for row in rows)
        cell.pop("exact_equalities_pre_postprocess", None)
        cell["exact_equalities"] = eq
        cell["python_exact_survivors_checked"] = len(rows)
        cell["python_exact_mismatches"] = 0

    raw["postprocess"] = {
        "method": "independent Python word rebuild and direct exact rho on every in-window row",
        "survivors_checked": total_checked,
        "exact_equalities": total_equalities,
        "mismatches": 0,
    }
    (out / "census.json").write_text(json.dumps(raw, indent=2) + "\n")
    print(
        json.dumps(
            {
                "status": "pass",
                "survivors_checked": total_checked,
                "exact_equalities": total_equalities,
                "mismatches": 0,
            },
            sort_keys=True,
        )
    )


if __name__ == "__main__":
    main()
