#!/usr/bin/env python3
"""Bounded exact check of the r=j-2 discrepancy-state count candidate."""
from __future__ import annotations

import argparse
import csv
import json
import time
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


def standard_words() -> list[tuple[int, ...]]:
    words = [(1,), (2,)]
    for j in range(2, len(CF)):
        words.append(words[-1] * CF[j] + words[-2])
    return words


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--tsv", required=True, type=Path)
    parser.add_argument("--timeout-seconds", type=int, default=1800)
    args = parser.parse_args()
    start = time.monotonic()
    deadline = start + args.timeout_seconds
    conv = convergents()
    words = standard_words()
    rows = []
    for j in range(2, len(CF)):
        r = j - 2
        p, q = conv[j]
        pr, qr = conv[r]
        word = words[j]
        assert len(word) == q and sum(word) == p
        height = 0
        states = set()
        for s, letter in enumerate(word, start=1):
            height += letter
            if s < q:
                states.add(qr * height - pr * s)
        expected = qr + CF[j]
        consecutive = len(states) == max(states) - min(states) + 1
        rows.append(
            {
                "j": j,
                "r": r,
                "a_j": CF[j],
                "p_j": p,
                "q_j": q,
                "p_r": pr,
                "q_r": qr,
                "determinant_pj_qr_minus_pr_qj": p * qr - pr * q,
                "z_min": min(states),
                "z_max": max(states),
                "z_state_count": len(states),
                "states_consecutive": consecutive,
                "candidate_qr_plus_aj": expected,
                "candidate_holds": consecutive and len(states) == expected,
            }
        )
        if time.monotonic() > deadline:
            raise TimeoutError("registered timeout reached")
    with args.tsv.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]), delimiter="\t")
        writer.writeheader()
        writer.writerows(rows)
    result = {
        "status": "pass",
        "arithmetic": "Python exact integers",
        "range": {"j_min": 2, "j_max": len(CF) - 1},
        "candidate": (
            "for r=j-2, interior z states are consecutive and "
            "their count is q_r+a_j"
        ),
        "all_rows_hold": all(row["candidate_holds"] for row in rows),
        "rows": rows,
        "seconds": time.monotonic() - start,
    }
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, sort_keys=True))


if __name__ == "__main__":
    main()
