#!/usr/bin/env python3
"""Exact sign/conductor/count preflight for the registered P3 cells."""
from __future__ import annotations

import argparse
import csv
import json
import math
import signal
from pathlib import Path

CF = [1, 1, 1, 2, 2, 3, 1, 5, 2, 23, 2, 2, 1]
CANDIDATES = {5: 4, 7: 5, 9: 5, 11: 5}


def alarm_handler(*_: object) -> None:
    raise TimeoutError("registered timeout reached")


def convergents() -> list[tuple[int, int]]:
    out: list[tuple[int, int]] = []
    pm2, pm1, qm2, qm1 = 0, 1, 1, 0
    for a in CF:
        p, q = a * pm1 + pm2, a * qm1 + qm2
        out.append((p, q))
        pm2, pm1, qm2, qm1 = pm1, p, qm1, q
    return out


def separated_triples(n: int) -> int:
    # Three sites selected from {1,...,n}, pairwise nonadjacent.
    # Shift t_i -> t_i-(i-1): C(n-2,3).
    return math.comb(n - 2, 3) if n >= 5 else 0


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", required=True)
    parser.add_argument("--timeout-seconds", type=int, default=60)
    args = parser.parse_args()
    signal.signal(signal.SIGALRM, alarm_handler)
    signal.alarm(args.timeout_seconds)

    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    conv = convergents()
    rows = []
    for j, r in CANDIDATES.items():
        p, q = conv[j]
        pn, qn = conv[j + 1]
        pr, qr = conv[r]
        two, three = 1 << p, 3**q
        dj = two - three
        dr = (1 << pr) - 3**qr
        width = q * qn
        gcd = math.gcd(abs(dj), abs(dr))
        triples = separated_triples(q - 1)
        raw = 8 * triples
        licensed = dj > 0 and gcd == 1 and abs(dr) > width
        rows.append(
            {
                "j": j,
                "p_j": p,
                "q_j": q,
                "power_comparison": "2^p>3^q" if dj > 0 else "2^p<3^q",
                "D_j_sign": (dj > 0) - (dj < 0),
                "D_j_abs_exact": (
                    str(abs(dj))
                    if abs(dj).bit_length() < 10_000
                    else f"abs(2^{p}-3^{q})"
                ),
                "D_j_bits": abs(dj).bit_length(),
                "r": r,
                "p_r": pr,
                "q_r": qr,
                "D_r_sign": (dr > 0) - (dr < 0),
                "D_r_abs": abs(dr),
                "gcd_Dr_Dj": gcd,
                "q_next": qn,
                "window_width": width,
                "modulus_exceeds_window": abs(dr) > width,
                "raw_separated_signed_configurations": raw,
                "licensed": licensed,
            }
        )

    selected = [
        row["j"]
        for row in rows
        if row["licensed"]
        and row["j"] in (5, 7)
        and row["raw_separated_signed_configurations"] <= 50_000_000
    ]
    result = {
        "arithmetic": "Python exact integers only",
        "candidate_rows": rows,
        "registered_selected_cells": [5, 7],
        "licensed_selected_cells": selected,
        "registered_raw_cap": 50_000_000,
        "fallback_sample_size": 1_000_000,
    }
    (out / "preflight.json").write_text(json.dumps(result, indent=2) + "\n")
    with (out / "preflight.tsv").open("w", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=list(rows[0]), delimiter="\t")
        writer.writeheader()
        writer.writerows(rows)
    print(json.dumps(result, sort_keys=True))
    if selected != [5, 7]:
        raise SystemExit("registered selected cells failed preflight")


if __name__ == "__main__":
    main()
