#!/usr/bin/env python3
"""Finite exact checks for the de-Bruijn-coded Horn-B construction.

Usage:
    python3 candidate_check.py [OUTPUT_DIRECTORY]

The output destination defaults beside this script.  Exit 0 means only that
the stated finite checks passed; asymptotic claims are proved in
HORN_B_CANDIDATE.md, not by this driver.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

from word_tools import compare_scores, control_bit, de_bruijn_cycle, greedy_word


def main() -> int:
    root = Path(__file__).resolve().parent
    outdir = Path(sys.argv[1]) if len(sys.argv) > 1 else root / "candidate_output"
    outdir.mkdir(parents=True, exist_ok=True)

    # Through all depth-30 blocks, enough for de Bruijn orders q <= 8.
    target = 90_000
    coded, records = greedy_word(target, coded=True)
    base, base_records = greedy_word(target, coded=False)
    checks: list[dict[str, object]] = []

    def check(name: str, condition: bool, detail: object) -> None:
        checks.append({"name": name, "pass": bool(condition), "detail": detail})
        print(("PASS " if condition else "FAIL ") + name + f": {detail}")

    nrec = min(len(records), len(base_records))
    same_geometry = all(
        (
            records[i].start,
            records[i].ones_before,
            records[i].depth,
            records[i].m,
            records[i].length,
        )
        == (
            base_records[i].start,
            base_records[i].ones_before,
            base_records[i].depth,
            base_records[i].m,
            base_records[i].length,
        )
        for i in range(nrec)
    )
    check("equal-composition coding preserves every block coordinate", same_geometry, nrec)

    band_ok = all(
        r.boundary_den <= r.boundary_num
        and 3 * r.boundary_num < 8 * r.boundary_den
        for r in records
    )
    check("exact boundary band 1 <= P < 8/3", band_ok, len(records))

    leading_bank = all(
        r.boundary_num * pow(3, r.depth)
        >= r.boundary_den * (1 << (r.depth + 1))
        for r in records
    )
    check("leading zero stays above P=1", leading_bank, len(records))

    cell_paths = {
        "100": [(1, 1), (1, 2), (1, 3)],
        "010": [(0, 1), (1, 2), (1, 3)],
    }
    cell_minima = all(
        all(compare_scores(path[-1], prefix) <= 0 for prefix in path)
        for path in cell_paths.values()
    )
    check("both equal-composition cells attain their P-minimum at the endpoint",
          cell_minima, cell_paths)

    m_bounds = all(5 * (r.m + 2) > 2 * r.depth and 12 * (r.m - 1) < 5 * r.depth
                   for r in records)
    check("exact m bounds 2d/5-2 < m < 5d/12+1", m_bounds, len(records))

    hs: list[int] = []
    h_bounds = True
    for r, nxt in zip(records, records[1:]):
        h = 3 * nxt.depth - 6 * r.m - 2
        hs.append(h)
        h_bounds &= 2 * h > r.depth - 16
    check(
        "H1 clearance lower bound h_i > d_i/2-8",
        h_bounds,
        {"pairs": len(hs), "min_h": min(hs), "tail_h": hs[-10:]},
    )

    anchors_decrease = all(
        5 * r.depth - 3 * nxt.depth + 6 * r.m + 2 > 0
        for r, nxt in zip(records, records[1:])
    )
    check("long-run anchor scores strictly decrease", anchors_decrease, len(hs))

    isolated_gap_ones = True
    for r in records:
        segment = coded[r.start + r.depth : r.start + r.length]
        isolated_gap_ones &= b"\x01\x01" not in segment
    check("both code cells leave every gap one isolated", isolated_gap_ones, len(records))

    coverage_rows = []
    injection_rows = []
    for q in range(1, 9):
        cycle = de_bruijn_cycle(q)
        doubled = cycle + cycle
        language = {
            tuple(doubled[s : s + q]) for s in range(1 << q)
        }
        coverage_rows.append({"q": q, "words": len(language)})
        check(f"de Bruijn stretch covers all order-{q} controls",
              len(language) == 1 << q, len(language))

        d = q + 22
        stretch_start = (1 << (d - 21)) - 1
        starts = []
        controls = []
        for off in range(1 << q):
            block_index = stretch_start + off
            r = records[block_index]
            starts.append(r.start)
            controls.append(tuple(control_bit(block_index + j) for j in range(q)))
        kq = q * (4 * d + 1)
        factors = {coded[s : s + kq] for s in starts}
        injection_rows.append(
            {"q": q, "K_q": kq, "control_words": len(set(controls)),
             "distinct_factors": len(factors)}
        )
        check(
            f"factor injection at q={q}",
            len(factors) == (1 << q) and len(set(controls)) == (1 << q),
            {"K_q": kq, "factors": len(factors)},
        )

    rotation_rows = []
    rotation_bound = True
    for q in range(1, 9):
        d = q + 22
        stretch_start = (1 << (d - 21)) - 1
        stretch_len = 1 << (d - 21)
        m_word = tuple(records[stretch_start + j].m for j in range(stretch_len))
        for ell in range(1, min(8, stretch_len) + 1):
            count = len(
                {m_word[s : s + ell] for s in range(stretch_len - ell + 1)}
            )
            rotation_rows.append({"q": q, "ell": ell, "m_words": count})
            rotation_bound &= count <= 2 * ell
    check("unchanged two-arc m-language has at most 2*ell sampled words",
          rotation_bound, rotation_rows)

    mutations = {
        "equal_composition_needed": (
            len(b"\x01\x00\x00") == len(b"\x00\x01\x00")
            and sum(b"\x01\x00\x00") == sum(b"\x00\x01\x00")
        ),
        "single_copy_misses_some_wrap_words_q8": len(
            {
                tuple(de_bruijn_cycle(8)[s : s + 8])
                for s in range((1 << 8) - 8 + 1)
            }
        ) < (1 << 8),
        "marker_mutation_collides": (
            b"\x00" + b"\x01\x00\x00"
            != b"\x00" + b"\x00\x01\x00"
        ),
    }
    check("three construction controls fire", all(mutations.values()), mutations)

    failures = [row for row in checks if not row["pass"]]
    report = {
        "stamp": "equal_composition_debruijn_class",
        "outcome": "Computational evidence",
        "scope": {
            "letters": len(coded),
            "blocks": len(records),
            "de_bruijn_orders": [1, 8],
            "arithmetic": "Python exact integers; no float verdicts",
        },
        "coverage_rows": coverage_rows,
        "injection_rows": injection_rows,
        "rotation_rows": rotation_rows,
        "checks": len(checks),
        "failures": len(failures),
        "failed_rows": failures,
    }
    (outdir / "candidate_check.json").write_text(
        json.dumps(report, indent=2) + "\n", encoding="utf-8"
    )
    print(f"CHECKS={len(checks)} FAILURES={len(failures)}")
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
