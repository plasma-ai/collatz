---
name: theory/wall/wallb/d4_d5/L209_word_only_kill/evidence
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
updated: 2026-09-05T00:54:50Z
---

# theory/wall/wallb/d4_d5/L209_word_only_kill/evidence

[[theory/wall/wallb/d4_d5/L209_word_only_kill/_index|..]]

[[theory/wall/wallb/d4_d5/L209_word_only_kill/evidence/main.py|main.py]]: ...

***

`main.py` is self-contained on the shared harness except for the
ruled exception: the dsc1 canonical checker is imported at RUNTIME
from `collatz/theory/g0_cycles/L167_marf_no_decrease_certificate/evidence/util`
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

Runtimes: ~0.07 s `--quick`, ~0.07 s default full.
