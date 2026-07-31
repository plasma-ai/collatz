#!/usr/bin/env python3
"""Check whether the page's j=7,8 counts are cyclic or fixed-cut counts."""

from __future__ import annotations

import argparse
import itertools
import sys
from pathlib import Path

from cluster_exact import apply_seams, standard_word


LEAD = (
    "math/g0_cycles/L372_area1_shell/doors/"
    "area_r_usable_depth_collapse/leads/adjacent_cluster_transport/_index.md"
)


def cyclic_rows(j: int) -> list[tuple[int, tuple[int, int, int], list[int], list[int]]]:
    word = standard_word(j)
    q = len(word)
    rows: list[tuple[int, tuple[int, int, int], list[int], list[int]]] = []
    for r in range(q):
        for signs in itertools.product((1, -1), repeat=3):
            changed = list(word)
            for offset, sign in enumerate(signs):
                seam = (r + offset) % q
                changed[(seam - 1) % q] += sign
                changed[seam] -= sign
            if min(changed) >= 1:
                before = [word[i % q] for i in range(r - 1, r + 3)]
                after = [changed[i % q] for i in range(r - 1, r + 3)]
                rows.append((r, signs, before, after))
    return rows


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--frozen-root", required=True)
    parser.add_argument(
        "--control", choices=("repair_interior_wording",), default=None
    )
    args = parser.parse_args()
    page = (Path(args.frozen_root).resolve() / LEAD).read_text()
    if args.control == "repair_interior_wording":
        page = page.replace(
            "closes **every** site at j = 7",
            "closes every fixed-cut **interior** site at j = 7",
        )

    expected = {7: (558, 566), 8: (1224, 1230)}
    every_site_sentence = "closes **every** site at j = 7" in page
    finding = False
    for j, (interior_claim, cyclic_expected) in expected.items():
        rows = cyclic_rows(j)
        if len(rows) != cyclic_expected:
            print(
                f"LOT5 CYCLIC SCOPE FAILED: j={j} cyclic count "
                f"{len(rows)} != {cyclic_expected}"
            )
            return 2
        q = len(standard_word(j))
        omitted = [row for row in rows if row[0] not in range(1, q - 2)]
        print(
            f"j={j} fixed_cut_claim={interior_claim} "
            f"cyclic_total={len(rows)} omitted={len(omitted)}"
        )
        print(f"j={j} first_omitted={omitted[0]}")
        finding |= every_site_sentence and len(rows) != interior_claim

    if finding:
        print(
            "CYCLIC-SCOPE FINDING CONFIRMED: 558/1224 are fixed-cut "
            "interior counts, not cyclic totals."
        )
        return 0
    print("CYCLIC-SCOPE FINDING ABSENT (wording repaired or source changed)")
    return 1


if __name__ == "__main__":
    sys.exit(main())
