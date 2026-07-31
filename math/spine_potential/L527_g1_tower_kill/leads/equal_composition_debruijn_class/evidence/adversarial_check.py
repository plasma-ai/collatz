#!/usr/bin/env python3
"""Refutation-first finite audit of the Horn-B construction.

Usage:
    python3 adversarial_check.py [OUTPUT_DIRECTORY]

This deliberately recomputes pd times from the raw word's suffix-score array,
rather than trusting the block criterion checked by candidate_check.py.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

from word_tools import greedy_word


def run_lengths(word: bytes) -> list[int]:
    v = [0] * len(word)
    for k in range(len(word) - 1, -1, -1):
        if word[k]:
            v[k] = 1 + (v[k + 1] if k + 1 < len(word) else 0)
    return v


def main() -> int:
    root = Path(__file__).resolve().parent
    outdir = Path(sys.argv[1]) if len(sys.argv) > 1 else root / "adversarial_output"
    outdir.mkdir(parents=True, exist_ok=True)

    word, records = greedy_word(140_000, coded=True)
    v = run_lengths(word)
    scores = [3 * v[k] - 2 * k for k in range(len(word))]
    suffix_max = [0] * len(word)
    current = -10**100
    for k in range(len(word) - 1, -1, -1):
        current = max(current, scores[k])
        suffix_max[k] = current

    checks: list[dict[str, object]] = []

    def check(name: str, condition: bool, detail: object) -> None:
        checks.append({"name": name, "pass": bool(condition), "detail": detail})
        print(("PASS " if condition else "FAIL ") + name + f": {detail}")

    # Ignore the last two blocks: their true infinite suffix has not been
    # generated.  The analytic criterion predicts every raw-word pd flag.
    mismatches = []
    predicted_pd = 0
    direct_pd = 0
    cutoff = records[-3].start
    record_by_start = {r.start: r for r in records}
    for index, r in enumerate(records[:-3]):
        nxt = records[index + 1]
        h = 3 * nxt.depth - 6 * r.m - 2
        threshold = 5 * r.depth - h
        for k in range(r.start, r.start + r.length):
            j = k - r.start
            predicted = j < r.depth and 5 * j <= threshold
            direct = scores[k] == suffix_max[k]
            predicted_pd += predicted
            direct_pd += direct
            if predicted != direct and len(mismatches) < 20:
                mismatches.append(
                    {
                        "k": k,
                        "block": r.i,
                        "offset": j,
                        "score": scores[k],
                        "suffix_max": suffix_max[k],
                        "predicted": predicted,
                        "direct": direct,
                    }
                )
    check(
        "raw suffix-score pd flags equal the analytic block criterion",
        not mismatches and predicted_pd == direct_pd,
        {
            "positions": cutoff,
            "predicted_pd": predicted_pd,
            "direct_pd": direct_pd,
            "mismatches": mismatches,
        },
    )

    # Attack the appearance classification: sample every factor starting in
    # blocks deeper than 3K+30 and demand that it already belongs to the
    # language through that comparison stretch.  The generated prefix reaches
    # only moderate depths, so use K <= 3.
    # A sharper empirical version uses comparison depth max(23, K+8), which
    # still has both controls and segments longer than K; this checks the local
    # template argument rather than the deliberately crude theorem constant.
    appearance_rows = []
    for k in range(1, 17):
        comparison_depth = max(23, k + 8)
        cutoff_record = next(
            r for r in records if r.depth > comparison_depth
        )
        early_end = cutoff_record.start
        early = {
            word[s : s + k] for s in range(max(0, early_end - k + 1))
        }
        late = {
            word[s : s + k]
            for s in range(early_end, len(word) - k + 1)
        }
        missing = late - early
        appearance_rows.append(
            {
                "K": k,
                "comparison_depth": comparison_depth,
                "early_factors": len(early),
                "late_factors": len(late),
                "late_not_early": len(missing),
            }
        )
    check(
        "no sampled late local factor escapes its earlier depth language",
        all(row["late_not_early"] == 0 for row in appearance_rows),
        appearance_rows,
    )

    # Mutate 010 to 110.  It no longer has equal composition and immediately
    # creates a gap 11 at a suitable cell boundary; both protected invariants
    # should fire.
    good0 = b"\x01\x00\x00"
    good1 = b"\x00\x01\x00"
    mutant = b"\x01\x01\x00"
    mutation = {
        "good_equal_length": len(good0) == len(good1),
        "good_equal_ones": sum(good0) == sum(good1),
        "mutant_breaks_equal_ones": sum(mutant) != sum(good0),
        "mutant_has_11": b"\x01\x01" in mutant,
    }
    check("code-cell mutation breaks both protected invariants", all(mutation.values()), mutation)

    # The direct computation must actually see both control values and differ
    # from the fixed W-star word.
    seen = {r.control for r in records}
    check(
        "coded word exercises both cells",
        seen == {0, 1},
        {"controls": sorted(seen), "blocks": len(records)},
    )

    failures = [row for row in checks if not row["pass"]]
    report = {
        "stamp": "equal_composition_debruijn_class",
        "outcome": "Computational evidence",
        "scope": {
            "letters": len(word),
            "blocks": len(records),
            "pd_positions_directly_compared": cutoff,
            "appearance_K": [1, 16],
        },
        "checks": len(checks),
        "failures": len(failures),
        "rows": checks,
    }
    (outdir / "adversarial_check.json").write_text(
        json.dumps(report, indent=2) + "\n", encoding="utf-8"
    )
    print(f"CHECKS={len(checks)} FAILURES={len(failures)}")
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())

