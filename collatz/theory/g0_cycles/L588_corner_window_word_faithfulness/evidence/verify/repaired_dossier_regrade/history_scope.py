#!/usr/bin/env python3
"""Compare the base and repaired frozen L588 trees byte-for-byte."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path


EXPECTED_CHANGED = {
    "_index.md",
    "evidence/verify/_index.md",
    "evidence/verify/frame_scope.py",
}

OLD_ROADMAP = """- [ ] Pool #4 re-verification of the repaired statement (verify debt,
  priced with the pool)."""

NEW_ROADMAP = """- [x] Second pooled adversarial cycle run: verdict refuted-as-stated on
  two dossier surfaces — the frozen keeper index counting three flipping
  controls against the runner/README/fresh-execution count of four, and
  the adopted `frame_scope.py` prose still calling the pinned claim
  unqualified while the card carries the x > X_w frame qualifier — with
  NO counterexample to the repaired mathematical statement (the 44
  half-open stretches, the unimodular lemma, and the (123,195) envelope
  failure all reproduced). Both surfaces repaired in place.
- [ ] Regrade of the repaired dossier in the next pooled verification
  cycle (verify debt, priced with the pool); under the concentration
  ruling a survival there routes to the kernel queue, not a third
  audit."""

OLD_KEEPER_COUNT = "all four legs plus the three flipping controls in one pass."
NEW_KEEPER_COUNT = "all four legs plus the four flipping controls in one pass."

OLD_FRAME_DOC = (
    '"""Attack L588\'s frame scopes and its unqualified first-descent '
    'consequence."""'
)
NEW_FRAME_DOC = (
    '"""Attack L588\'s frame scopes and the historical unqualified '
    "first-descent sentence (the current card carries the x > X_w frame "
    'qualifier; this leg preserves the old x = 1 boundary attack as a control)."""'
)
OLD_FRAME_COMMENT = """    # Consequence-surface attack.  The frozen statement says, without an x>1
    # or above-floor qualifier, that the first strict integer-descent index
    # equals the first word-descent index whenever either is below J."""
NEW_FRAME_COMMENT = """    # Consequence-surface attack against the HISTORICAL unqualified sentence
    # (the current card qualifies the consequence to x > X_w; x = 1 sits
    # outside that frame and this leg documents why the qualifier is needed)."""


def inventory(root: Path) -> dict[str, bytes]:
    if not root.is_dir():
        raise AssertionError(f"missing tree: {root}")
    return {
        path.relative_to(root).as_posix(): path.read_bytes()
        for path in sorted(root.rglob("*"))
        if path.is_file()
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--base-subject", required=True, type=Path)
    parser.add_argument("--frozen-subject", required=True, type=Path)
    parser.add_argument("--control", action="store_true")
    args = parser.parse_args()
    try:
        base = inventory(args.base_subject.resolve())
        frozen = inventory(args.frozen_subject.resolve())
    except (AssertionError, OSError) as exc:
        print(f"FAIL history-scope: {exc}")
        print("VERDICT=FAIL")
        return 1
    changed = {
        name
        for name in base.keys() | frozen.keys()
        if base.get(name) != frozen.get(name)
    }
    if args.control:
        changed.add("_proof.md")
    base_card = base["_index.md"].decode()
    frozen_card = frozen["_index.md"].decode()
    exact_roadmap_change = (
        base_card.count(OLD_ROADMAP) == 1
        and OLD_ROADMAP not in frozen_card
        and base_card.replace(OLD_ROADMAP, NEW_ROADMAP, 1) == frozen_card
    )
    base_keeper = base["evidence/verify/_index.md"].decode()
    frozen_keeper = frozen["evidence/verify/_index.md"].decode()
    exact_count_change = (
        base_keeper.count(OLD_KEEPER_COUNT) == 1
        and OLD_KEEPER_COUNT not in frozen_keeper
        and base_keeper.replace(OLD_KEEPER_COUNT, NEW_KEEPER_COUNT, 1)
        == frozen_keeper
    )
    base_frame = base["evidence/verify/frame_scope.py"].decode()
    frozen_frame = frozen["evidence/verify/frame_scope.py"].decode()
    exact_frame_prose_change = (
        base_frame.count(OLD_FRAME_DOC) == 1
        and base_frame.count(OLD_FRAME_COMMENT) == 1
        and OLD_FRAME_DOC not in frozen_frame
        and OLD_FRAME_COMMENT not in frozen_frame
        and base_frame.replace(OLD_FRAME_DOC, NEW_FRAME_DOC, 1).replace(
            OLD_FRAME_COMMENT, NEW_FRAME_COMMENT, 1
        )
        == frozen_frame
    )
    core_unchanged = all(
        name not in changed for name in ("_proof.md", "evidence/main.py")
    )
    ok = (
        len(base) == 13
        and len(frozen) == 13
        and changed == EXPECTED_CHANGED
        and exact_roadmap_change
        and exact_count_change
        and exact_frame_prose_change
        and core_unchanged
    )
    print(f"BASE_FILES={len(base)} FROZEN_FILES={len(frozen)}")
    print("CHANGED_FILES=" + ",".join(sorted(changed)))
    print(f"EXPECTED_CHANGED_ONLY={changed == EXPECTED_CHANGED}")
    print(f"CARD_CHANGE_IS_EXACT_ROADMAP_FILING={exact_roadmap_change}")
    print(f"KEEPER_CHANGE_IS_EXACT_COUNT_REPAIR={exact_count_change}")
    print(f"FRAME_CHANGE_IS_EXACT_PROSE_RELABEL={exact_frame_prose_change}")
    print(f"PROOF_AND_AUTHOR_ENGINE_UNCHANGED={core_unchanged}")
    print(f"CONTROL={args.control}")
    print("VERDICT=" + ("PASS" if ok else "FAIL"))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
