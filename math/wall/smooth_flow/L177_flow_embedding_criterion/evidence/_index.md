---
name: wall/smooth_flow/L177_flow_embedding_criterion/evidence
desc: |
  Machine evidence for L177: exact endpoint identities and certified
  open preconditions of the hypothesis class for f_C, the
  commuting-iterate instances of the rigidity lemmas (clock shift
  laws for G = f^k, k = 1..3), the certified canonical-interpolation
  failure between the pins, and the corollary's consumed floor
  re-proven from scratch. Green: quick ~21 s (15 checks), full
  ~2 min (27 checks, raised precision).
tags: []
sources: []
created: 2026-07-23T22:59:46Z
updated: 2026-07-28T10:09:56Z
---

# wall/smooth_flow/L177_flow_embedding_criterion/evidence

[[wall/smooth_flow/L177_flow_embedding_criterion/_index|..]]

[[wall/smooth_flow/L177_flow_embedding_criterion/evidence/main.py|main.py]]:
Certified interval verification of f_C's hypothesis-class membership
(exact endpoint identities, certified open preconditions), the
rigidity-lemma clock shifts at f_C^k, the certified
canonical-interpolation failure, and a from-scratch re-proof of the
consumed oscillation floor.

***

The suite proves the hypothesis-class membership of f_C exactly
(endpoint values and multipliers as rational identities, open
preconditions certified by subdivided mean-value bounds), then
exercises the criterion's mechanism rather than its conclusion:
the clock shift laws for the commuting iterates G = f^k
(k = 1..3), the certified failure of canonical interpolation
between the two frozen pins (the corollary's engine), and a
from-scratch re-proof of the consumed L171 floor. Runtimes:
--quick ~21 s (15 checks); default full ~2 min (27 checks, the
same claims re-proven at raised precision and depth).
