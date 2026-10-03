#!/usr/bin/env python3
# evidence: entry historical 2026-07-31
"""Static/data attack on the extended package's agreement claim.

Adoption repair (paths only, never a check): the frozen extraction root the
reviewer read from its own runtime storage is now a required argument, as in the
sibling mutation_gate.py.  Supply a `git archive` extraction of the pinned
commit; every assertion below is the reviewer's, unchanged.
"""

import argparse
import ast
import json
import pathlib
from fractions import Fraction


REL = pathlib.Path("math/g2_divergence/L565_ks_mass_closing_composite/routes/st_free_charge_financing/evidence/extended_levels")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("frozen_archive_root")
    args = parser.parse_args()
    p = pathlib.Path(args.frozen_archive_root).resolve() / REL
    rs_text = (p / "rs_census.py").read_text()
    cl_text = (p / "rs_class_aggregates.py").read_text()
    ast.parse(rs_text); ast.parse(cl_text)

    # Both programs use exactly the same forward enumeration primitive and
    # the same threshold/chain classifiers.  These tokens identify the shared
    # bug class rather than merely similar output formatting.
    shared = [
        "for x in range(lo + 1", "t = 3 * x + 1",
        "(t & -t).bit_length() - 1", "10000 * g > 6637 * j",
        "100 * chain > 66 * j + 100",
    ]
    for token in shared:
        assert token in rs_text and token in cl_text, token
    print("STRUCTURAL_INDEPENDENCE_CLAIM=REFUTED shared_forward_core=5/5")

    ratios = []
    for j in (16, 18, 20, 22, 24, 26, 28, 30):
        d = json.loads((p / f"rs_{j}.json").read_text())["results"][0]
        assert d["filter_excludes_nothing"]
        assert d["slope_A"]["plus1_nondip"] == d["ceiling_B"]["plus1_nondip"]
        assert d["slope_A"]["plus1_nondip"] > 0
        ratios.append((j, Fraction(d["min_interior_over_all_windows"], d["dip_floor"])))
    print("FROZEN_DATA_CORE=PASS filters_vacuous_and_proxy_violation_counts_agree")

    # "halving every two levels" is not an exact relation: already 24->26 is
    # about .65, not 1/2.  The concrete equality mutation is rejected exactly.
    for (j0, r0), (j1, r1) in zip(ratios[4:], ratios[5:]):
        if 2 * r1 != r0:
            print(f"HALVING_SENTENCE_REFUTED j={j0}->{j1} ratio_next/ratio_prev={r1/r0}")
    assert any(2 * b != a for (_, a), (_, b) in zip(ratios[4:], ratios[5:]))
    print("negative_control=REJECTED (asserted exact halving)")

    records = []
    for name in ("class_aggregates_to24.json", "class_aggregates_26_30.json"):
        records.extend(json.loads((p / name).read_text()))
    records.sort(key=lambda r: r["j"])
    low = [Fraction(r["n_low"] * r["j"]**4, 1 << r["j"]) for r in records]
    assert all(a < b for a, b in zip(low, low[1:]))
    high_records = [r for r in records if r["j"] >= 20]
    high = [Fraction(r["c_high_sum"] * r["j"]**3, 1 << r["j"]) for r in high_records]
    assert high[-1] > high[0]  # the page says net 163 -> 404, not monotone
    print("NORMALIZED_SHAPE_TRENDS=PASS exact Fractions (LOW monotone; HIGH net rise)")


if __name__ == "__main__":
    main()
