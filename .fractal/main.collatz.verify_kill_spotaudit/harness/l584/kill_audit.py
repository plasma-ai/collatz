#!/usr/bin/env python3
"""Disjoint exact reproduction of the L584 displayed-window kill.

The steward's carrier generates a mechanical word, enumerates complete finite
factor languages, audits affine carries, and reverse-solves parity residues.
This leg uses none of those primitives.  It substitutes three finite
continued-fraction numerator triples into the two definitions printed on the
frozen card and compares the resulting integers with the card's displayed
window-price sentence.
"""

from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path


PIN = "bfee10d38d829b5326df0e757213070aea9bde8d"
CARD_PATH = (
    "math/g2_divergence/z/"
    "L584_canonical_word_values_form_all_scale/_index.md"
)
REPORT_PIN = "50226448d37e831c855005480698a6a1ca3bf7a4"
REPORT_PATH = ".fractal/main.collatz.g2p.verify_g2p_pool3/REPORT.md"

# (h, q, h', h'') for exactly the three displayed price examples.
RUNGS = (
    (19, 12, 65, 84),
    (84, 53, 485, 1054),
    (1054, 665, 24727, 50508),
)
FROZEN_WINDOWS = (312, 2672, 126792)
FROZEN_BASELINES = (83, 568, 25780)


def committed_text(repo: Path, revision: str, path: str) -> str:
    result = subprocess.run(
        ["git", "-C", str(repo), "show", f"{revision}:{path}"],
        check=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        timeout=60,
    )
    return result.stdout.decode("utf-8")


def check(name: str, condition: bool, detail: str) -> bool:
    print(f"{'PASS' if condition else 'FAIL'} {name}: {detail}")
    return condition


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--repo", type=Path, default=Path("."))
    parser.add_argument(
        "--mutation",
        choices=("none", "repair-windows", "swap-clock"),
        default="none",
        help="repair the killed display or replace its map/clock fence",
    )
    args = parser.parse_args()
    repo = args.repo.resolve()

    card = committed_text(repo, PIN, CARD_PATH)
    report = committed_text(repo, REPORT_PIN, REPORT_PATH)
    normalized_card = " ".join(card.split())
    normalized_report = " ".join(report.split())

    n_values = tuple(h + hp - 2 for h, _q, hp, _hpp in RUNGS)
    lambda_values = tuple(
        n + hpp + hp - 1
        for n, (_h, _q, hp, hpp) in zip(n_values, RUNGS, strict=True)
    )
    lambda_plus_n = tuple(
        lam + n for lam, n in zip(lambda_values, n_values, strict=True)
    )
    n_plus_one = tuple(n + 1 for n in n_values)

    windows = FROZEN_WINDOWS
    baselines = FROZEN_BASELINES
    if args.mutation == "repair-windows":
        windows = lambda_values
        baselines = n_values

    map_clock = (
        "T(x) = (3x+1)/2 for x odd, x/2 for x even" in normalized_card
        and "parity BEFORE each step" in normalized_card
        and "[map: T; q = 3 committed domain;" in card
    )
    if args.mutation == "swap-clock":
        map_clock = False

    display_present = (
        "windows 312 / 2672 / 126792 letters against 83 / 568 / 25780"
        in normalized_card
    )
    definitions_present = (
        "N = h + h' - 2; Lambda = N + h'' + h' - 1." in normalized_card
        and "factor Lambda/N" in normalized_card
    )
    rows = tuple(
        (h, q, n, lam, shown, baseline)
        for (h, q, _hp, _hpp), n, lam, shown, baseline in zip(
            RUNGS,
            n_values,
            lambda_values,
            windows,
            baselines,
            strict=True,
        )
    )

    results = [
        check("frozen_card_and_pin", "id: L584" in card, f"pin={PIN}"),
        check(
            "map_and_clock_fence",
            map_clock,
            "positive shortcut T; parity recorded before each step",
        ),
        check(
            "definition_and_display_clauses_present",
            definitions_present and display_present,
            "N, Lambda, Lambda/N, and all 6 displayed integers found",
        ),
        check(
            "exact_definition_substitution",
            n_values == (82, 567, 25779)
            and lambda_values == (230, 2105, 101013),
            f"N={n_values}; Lambda={lambda_values}",
        ),
        check(
            "displayed_windows_are_lambda_plus_n",
            windows == lambda_plus_n,
            f"displayed={windows}; Lambda+N={lambda_plus_n}",
        ),
        check(
            "displayed_windows_are_not_lambda",
            all(
                shown != lam
                for shown, lam in zip(windows, lambda_values, strict=True)
            ),
            f"displayed={windows}; Lambda={lambda_values}",
        ),
        check(
            "displayed_baselines_are_n_plus_one",
            baselines == n_plus_one and baselines != n_values,
            f"displayed_baselines={baselines}; N+1={n_plus_one}; N={n_values}",
        ),
        check(
            "steward_clause_characterization_matches",
            (
                "every displayed numerator is \\(\\Lambda+N\\)"
                in normalized_report
                and "not \\(\\Lambda\\)" in normalized_report
                and "This is not rounding or convention."
                in normalized_report
            ),
            "report names the exact Lambda+N versus Lambda contradiction",
        ),
        check(
            "surviving_core_is_scoped_out",
            (
                "central per-rung exclusion survived" in normalized_report
                and "fixed-phase plateau, D+ sandwich, Theorem-C inequality"
                in normalized_report
                and "does not claim a counterexample to that narrower core"
                in normalized_report
            ),
            "report preserves the narrower core and kills the pinned display",
        ),
    ]

    for h, q, n, lam, shown, baseline in rows:
        print(
            f"ROW ({h},{q}) N={n} Lambda={lam} "
            f"displayed_window={shown} displayed_baseline={baseline}"
        )
    print(f"python={sys.version.split()[0]}")
    print(
        "arithmetic=exact integers; route=definition substitution only; "
        "no words, factors, carries, parity residues, or floating point"
    )
    print(f"checks={sum(results)}/{len(results)}")
    passed = all(results)
    print(f"RESULT {'PASS' if passed else 'FAIL'}")
    return 0 if passed else 1


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (RuntimeError, subprocess.SubprocessError) as error:
        print(f"HARNESS ERROR: {error}", file=sys.stderr)
        raise SystemExit(2)
