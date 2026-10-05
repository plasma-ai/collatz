#!/usr/bin/env python3
"""Page-coupled audit of L588's repair surfaces against the preceding review."""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path


def compact(text: str) -> str:
    return " ".join(text.split())


def read(path: Path) -> str:
    if not path.is_file():
        raise AssertionError(f"missing frozen surface: {path}")
    return path.read_text(encoding="utf-8")


def check_control_count(
    subject: Path, license_text: str, mutant: str
) -> tuple[bool, list[str]]:
    keeper = compact(read(subject / "evidence/verify/_index.md"))
    readme = read(subject / "evidence/verify/README.md")
    runner = read(subject / "evidence/verify/run_all.sh")
    if mutant == "count-three":
        keeper = keeper.replace(
            "all four legs plus the four flipping controls",
            "all four legs plus the three flipping controls",
            1,
        )
    described = "all four legs plus the four flipping controls" in keeper
    readme_controls = len(
        re.findall(r"^python3 .* --control ", readme, flags=re.MULTILINE)
    )
    runner_controls = len(re.findall(r"^run_fail ", runner, flags=re.MULTILINE))
    licensed = (
        "Change “three flipping controls” to “four flipping controls” "
        "in the keeper index."
        in license_text
    )
    ok = licensed and described and readme_controls == 4 and runner_controls == 4
    return ok, [
        f"PRIOR_REVIEW_REQUIRES_FOUR={licensed}",
        f"KEEPER_INDEX_SAYS_FOUR={described}",
        f"README_CONTROL_COMMANDS={readme_controls}",
        f"RUNNER_RUN_FAIL_ROWS={runner_controls}",
    ]


def check_stale_readme(
    subject: Path, license_text: str, mutant: str
) -> tuple[bool, list[str]]:
    card = compact(read(subject / "_index.md"))
    readme = compact(read(subject / "evidence/verify/README.md"))
    if mutant == "repair-readme":
        readme = readme.replace(
            "The first leg exhibits the exact consequence-surface "
            "counterexample at `x = 1`;",
            "The first leg preserves the historical x = 1 boundary attack;",
            1,
        ).replace(
            "Its `x = 1` witness attacks the card's consequence sentence, "
            "which the candidate's threshold-success loop excludes.",
            "Its x = 1 witness documents why the current qualifier is needed.",
            1,
        )
    current_qualified = (
        "Consequently, for every odd x > X_w" in card
        and "The qualifier is not removable: x = 1" in card
    )
    stale_counterexample = (
        "The first leg exhibits the exact consequence-surface counterexample "
        "at `x = 1`;" in readme
    )
    stale_attack = (
        "Its `x = 1` witness attacks the card's consequence sentence" in readme
    )
    prior_review_found_stale_scope = (
        "The stale adopted script description independently misstates "
        "the repaired frozen scope."
        in license_text
    )
    # This is an attack leg: PASS means the exact repaired-dossier
    # contradiction was found.
    found = (
        prior_review_found_stale_scope
        and current_qualified
        and stale_counterexample
        and stale_attack
    )
    return found, [
        f"PRIOR_REVIEW_NAMES_STALE_SCOPE={prior_review_found_stale_scope}",
        f"CURRENT_CARD_HAS_X_GT_XW_QUALIFIER={current_qualified}",
        f"README_CALLS_X1_CURRENT_COUNTEREXAMPLE={stale_counterexample}",
        f"README_SAYS_X1_ATTACKS_CURRENT_CARD={stale_attack}",
    ]


def check_current_leg(
    subject: Path, license_text: str, mutant: str
) -> tuple[bool, list[str]]:
    verify = subject / "evidence/verify"
    sources = {path.name: read(path) for path in sorted(verify.glob("*.py"))}
    if mutant == "add-current-leg":
        sources["current_first_descent.py"] = (
            "from pathlib import Path\n"
            "card = Path('_index.md').read_text()\n"
            "assert 'for every odd x > X_w' in card\n"
            "assert first_integer_descent == first_word_descent\n"
        )
    page_coupled = any(
        ("_index.md" in source)
        and (".read_text(" in source or "open(" in source)
        for source in sources.values()
    )
    current_first_descent = any(
        ("first_integer_descent" in source or "first_integer" in source)
        and ("first_word_descent" in source or "first_word" in source)
        and ("x > X_w" in source or "X_WORD" in source)
        and name != "frame_scope.py"
        for name, source in sources.items()
    )
    frame = sources.get("frame_scope.py", "")
    historical_relabel = (
        "historical unqualified first-descent sentence" in frame
        and "the current card carries the x > X_w frame qualifier" in frame
        and "HISTORICAL unqualified sentence" in frame
    )
    licensed_addition = (
        "Relabel `frame_scope.py` as a historical regression for the old "
        "sentence, and add a current-statement leg that checks the repaired "
        "\\(x>X_w\\) qualifier and its first-descent derivation."
        in license_text
    )
    # PASS means the promised current-statement addition is still absent.
    missing = (
        licensed_addition
        and historical_relabel
        and not page_coupled
        and not current_first_descent
    )
    return missing, [
        f"PRIOR_REVIEW_REQUIRES_CURRENT_LEG={licensed_addition}",
        f"FRAME_SCOPE_HISTORICALLY_RELABELED={historical_relabel}",
        f"KEEPER_READS_CURRENT_CARD={page_coupled}",
        f"CURRENT_FIRST_DESCENT_LEG_PRESENT={current_first_descent}",
        "FRAME_SCOPE_BODY_NOTE=existing finite framed-equivalence samples "
        "were unchanged by the repair diff",
    ]


def check_caps_sentence(
    subject: Path, license_text: str, mutant: str
) -> tuple[bool, list[str]]:
    card = compact(read(subject / "_index.md"))
    if mutant == "clarify-caps":
        card = card.replace(
            "frame deletion past 122 needs residue-class information",
            "this cap-only envelope needs additional information past 122",
            1,
        )
    cap_result = (
        "every envelope derived from the chain and realisability caps fails "
        "at j = 123" in card
    )
    necessity_sentence = (
        "frame deletion past 122 needs residue-class information" in card
    )
    open_scope = (
        "Whether item 2 survives deleting its frame at the remaining indices"
        in card
        and "is **open**. What is proved" in card
        and "no envelope built from item 4's caps alone passes" in card
    )
    licensed_caps_only = (
        "Keep the \\(j=123\\) limitation expressly caps-only: what is proved "
        "is that the displayed chain/realisability-cap envelope cannot cross "
        "\\(123\\), not that every possible frame-deletion proof must use "
        "residue classes."
        in license_text
    )
    # Secondary attack only: the proved cap-family wall is followed by a
    # stronger necessity sentence. The report does not rely on this leg alone.
    found = licensed_caps_only and cap_result and necessity_sentence and open_scope
    return found, [
        f"PRIOR_REVIEW_REQUIRES_CAPS_ONLY={licensed_caps_only}",
        f"CAP_ONLY_ENVELOPE_FAILURE_STATED={cap_result}",
        f"UNQUALIFIED_RESIDUE_NECESSITY_STATED={necessity_sentence}",
        f"GENERAL_FRAME_DELETION_REMAINS_OPEN={open_scope}",
    ]


CHECKS = {
    "control-count": check_control_count,
    "stale-readme": check_stale_readme,
    "current-leg": check_current_leg,
    "caps-sentence": check_caps_sentence,
}


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--subject", required=True, type=Path)
    parser.add_argument("--license", required=True, type=Path)
    parser.add_argument("--check", required=True, choices=sorted(CHECKS))
    parser.add_argument(
        "--mutant",
        choices=(
            "none",
            "count-three",
            "repair-readme",
            "add-current-leg",
            "clarify-caps",
        ),
        default="none",
    )
    args = parser.parse_args()
    try:
        license_text = compact(read(args.license.resolve()))
        ok, details = CHECKS[args.check](
            args.subject.resolve(), license_text, args.mutant
        )
    except (AssertionError, OSError) as exc:
        print(f"FAIL {args.check}: {exc}")
        print("VERDICT=FAIL")
        return 1
    for detail in details:
        print(detail)
    print(f"MUTANT={args.mutant}")
    print(f"{'PASS' if ok else 'FAIL'} {args.check}")
    print("VERDICT=" + ("PASS" if ok else "FAIL"))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
