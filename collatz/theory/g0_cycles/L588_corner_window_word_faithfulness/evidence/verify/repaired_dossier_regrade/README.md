---
name: theory/g0_cycles/L588_corner_window_word_faithfulness/evidence/verify/repaired_dossier_regrade/README
title: L588 repaired-dossier regrade harness
desc: Rerun instructions and leg inventory for the independent regrade harness retained for the repaired L588 dossier at frozen revision 5204a79c -- author rerun, keeper census, four page-coupled audits against the preceding review's repair requirements, base-to-frozen repair-scope check, disjoint word-first reproduction, six planted controls.
tags: []
sources: []
created: 2026-09-17T17:09:26Z
updated: 2026-09-17T17:09:26Z
---

# L588 repaired-dossier regrade harness

***

Run from the repository root; every program is standard-library Python 3
(`PYTHON` overrides the interpreter):

```sh
bash collatz/theory/g0_cycles/L588_corner_window_word_faithfulness/evidence/verify/repaired_dossier_regrade/run.sh
```

The runner extracts frozen commit
`5204a79cc259b282121763f233f2bc7486dde708` and the preceding review's base
`f5846e4a723a0204af3de740b1ea7deb75f726ec` with `git archive` into a temporary
directory removed on exit. It then:

- reruns the author's default 40-check driver and verifies that the committed
  summary is reproduced byte-for-byte;
- runs the adopted four ordinary keeper legs and all four planted controls,
  checking the repaired control-count census against the index, README, runner,
  and actual output;
- cross-reads the frozen card, the preceding review's repair requirements
  (`assets/repair_requirements.md`), and every keeper description. The script
  docstring is now honestly historical, but the keeper README still says that
  \(x=1\) is a counterexample to the current card and that it "attacks the
  card's consequence sentence." The frozen card instead expressly assumes
  \(x>X_w\) and says \(x=1\) is excluded. No keeper script reads the current
  card, and the repair diff added no current-statement first-descent leg;
- confirms that the base-to-frozen repair changed only the card/roadmap, keeper
  index, and `frame_scope.py` prose, never the proof or author engine; and
- independently enumerates all 24,309 positive exponent compositions of
  lengths 1-8 and excess height at most 8. It solves each word's odd residue
  class modulo \(2^{c+1}\), then uses literal orbit iteration only as a
  cross-check. This word-first route is structurally disjoint from the author's
  starting-integer and continued-fraction certificate route.

Every leg has a demonstrated failing input. The runner regresses the repaired
count, repairs the stale README contradiction, plants a current-statement leg,
injects a forbidden proof change, changes the word modulus, and narrows the
caps-only consequence sentence. Each control must print
`CONTROL_FLIP ... observed` together with the failing output.

The expected repaired-dossier verdict is **refuted-as-stated**. The repaired
mathematical statement and the four-control repair reproduce; the exact witness
is the still-stale keeper README plus the absent current-statement leg that the
preceding review's repair requirements promised. A green run ends with
`REGRADE_RESULT PASS (verdict witnesses reproduced: refuted-as-stated)` and
exit 0.
