---
name: wall/wallb/d4_d5/L209_word_only_kill/evidence
desc: |
  Machine evidence for L209: the canonical-checker gate (runtime
  import from L167's landed evidence home), window-word constancy on
  all four kill families, the general-q climb words, all separation
  witnesses with exact replays, the backward-tree re-discovery
  inside its fence, the E = 11 fiber census, and the fenced
  row-adjacent s4 raw-scalar verdict.
tags: []
sources: []
created: 2026-07-24T03:22:19Z
updated: 2026-07-24T03:22:19Z
---

# wall/wallb/d4_d5/L209_word_only_kill/evidence

[[wall/wallb/d4_d5/L209_word_only_kill/_index|..]]

[[wall/wallb/d4_d5/L209_word_only_kill/evidence/main.py|main.py]]: Exact
integer/Fraction verifier (deterministic, sub-second): the canonical dsc1
checker gated by its selftest (runtime import from L167's landed evidence),
(t, w)-constant K-window parity words on all four kill families across the
full grid to t = 601, the constant 1^8 climb words at q in {3, 5, 9},
Theorem B's forward witness pairs at all three q with equal (r, E) and
different first letter, the INTO-1 witness replayed exactly and re-found by
the fenced backward tree with the E = 11 fiber census, and the fenced
row-adjacent s4 raw-scalar verdict via exact Fraction valuations.

***

`main.py` is self-contained on the shared harness except for the
ruled exception: the dsc1 canonical checker is imported at RUNTIME
from `math/g0_cycles/L167_marf_no_decrease_certificate/evidence/util`
(custody preserved -- cited, never copied) and gated by its
enclosure-witness selftest plus a Farkas known-answer pair with an
armed negative control. All other legs are re-derivations from the
statements they check. Exact integer/Fraction arithmetic only,
deterministic, exit 0 = green. The s4 raw-scalar leg is
row-adjacent FENCED data, explicitly outside this row's statement
(cited by L208's label-discipline block and the door ledger on
L210).

The INTO-1 backward tree honors the loud fence: depth <= 4,
letters e <= 20 (the witness pair sits at depth 2). `--quick`
trims the family grid to t <= 200; default full runs t <= 601.

Runtimes (this machine): ~0.07 s `--quick`, ~0.07 s default full.
