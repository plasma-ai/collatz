---
name: theory/g0_cycles/L588_corner_window_word_faithfulness/evidence/verify/repaired_dossier_regrade
desc: |
  Independent harness retained for the regrade of the repaired L588
  dossier at frozen revision 5204a79c: author rerun, adopted keeper
  census, four page-coupled audits against the preceding review's
  repair requirements, base-to-frozen repair-scope check, disjoint
  word-first reproduction, six planted controls; reruns green from a
  fresh clone (exit 0).
tags: []
sources: []
created: 2026-09-17T17:09:26Z
updated: 2026-09-17T17:09:26Z
---

# theory/g0_cycles/L588_corner_window_word_faithfulness/evidence/verify/repaired_dossier_regrade

[[theory/g0_cycles/L588_corner_window_word_faithfulness/evidence/verify/_index|..]]

[[theory/g0_cycles/L588_corner_window_word_faithfulness/evidence/verify/repaired_dossier_regrade/README|README]]: Rerun instructions and leg inventory for the independent regrade harness retained for the repaired L588 dossier at frozen revision 5204a79c -- author rerun, keeper census, four page-coupled audits against the preceding review's repair requirements, base-to-frozen repair-scope check, disjoint word-first reproduction, six planted controls.

[[theory/g0_cycles/L588_corner_window_word_faithfulness/evidence/verify/repaired_dossier_regrade/history_scope.py|history_scope.py]]: ...

[[theory/g0_cycles/L588_corner_window_word_faithfulness/evidence/verify/repaired_dossier_regrade/run.sh|run.sh]]: ...

[[theory/g0_cycles/L588_corner_window_word_faithfulness/evidence/verify/repaired_dossier_regrade/surface_audit.py|surface_audit.py]]: ...

[[theory/g0_cycles/L588_corner_window_word_faithfulness/evidence/verify/repaired_dossier_regrade/word_first_reproduction.py|word_first_reproduction.py]]: ...

***

The independent harness whose verdict the claim's
[[theory/g0_cycles/L588_corner_window_word_faithfulness/verification_record|verification record]]
carries: the regrade of the repaired L588 dossier at frozen revision
`5204a79cc259b282121763f233f2bc7486dde708`, judged against the repair
requirements of the preceding independent review at base
`f5846e4a723a0204af3de740b1ea7deb75f726ec`. `run.sh` extracts both
revisions with `git archive`, reruns the author's default driver and
checks that the committed summary is reproduced byte-for-byte, runs the
adopted four-leg keeper harness with its four controls, runs the four
page-coupled audits (`surface_audit.py`), the base-to-frozen
repair-scope check (`history_scope.py`) and the disjoint word-first
reproduction (`word_first_reproduction.py`), and demonstrates six
planted controls that must fail. Exit 0 with terminal line
`REGRADE_RESULT PASS (verdict witnesses reproduced: refuted-as-stated)`
means every verdict witness was reproduced; README carries the rerun
contract.

**Provenance and repairs.** The five files were recovered from commit
`69a4ef381c8c1d79ea82f221a644ba4ffbde77bc`, where they were the
reviewer's tracked `harness/lot3_l588_regrade/` directory (`README.md`,
`run.sh`, `surface_audit.py`, `history_scope.py`,
`word_first_reproduction.py`); the commit after it removed the
reviewer's runtime tree from the repository. The mathematical checks,
their expected values and the frozen subject are unchanged;
`word_first_reproduction.py` is byte-identical. The differences, visible
in version control against that commit:

- `run.sh`: the interpreter default `tmp/venv/bin/python` under the
  reviewer's runtime tree is `$(command -v python3)` (`PYTHON` still
  overrides it; every program is standard-library only); the scratch
  directory under that tree is `mktemp -d`; the repair-requirements
  input, extracted from the frozen revision at the earlier reviewer's
  runtime path, is the retained excerpt `assets/repair_requirements.md`
  (the `git archive` of the frozen revision now extracts the claim tree
  alone); the runtime-tree variable is dropped.
- Vocabulary: the runner's shell variables, flags and printed labels
  named after the review batch's numbering, and the two module
  docstrings that named the earlier review by its runtime name, are
  written in the corpus's terms (subject, prior review, regrade result)
  under convention 9; no check, constant or expected value changed. The
  expected frozen-page texts quoted inside `history_scope.py`
  (`OLD_ROADMAP`, `NEW_ROADMAP`) are the frozen pages' own words and are
  unchanged.
- README is rewritten as a corpus page (frontmatter, the run path at the
  retained location, the same vocabulary substitutions); its leg
  inventory and expected verdict are the original's.
- `assets/repair_requirements.md` retains, verbatim, the four sentences
  of the preceding review's report that the page-coupled audits test by
  substring; it is cited by the commit it was taken from on its own
  first lines.

Rerun on 2026-09-17 from this repository (Python 3.13.12): exit 0,
terminal line
`REGRADE_RESULT PASS (verdict witnesses reproduced: refuted-as-stated)`,
all six controls observed (`count_regression`,
`readme_page_copy_repair`, `current_leg_added`, `caps_narrowed`,
`history_core_change`, `word_modulus`).

`run.sh` compares the dossier as it stood on 2026-07-31 with its base of
2026-07-30; it is declared historical and is not rerun.
