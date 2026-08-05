---
name: spine_potential/L315_reaching_one_iff_kills/leads/anchor_horn_split/evidence
desc: |
  Exit-bound stdlib evidence: Prop 1 across ten seeds (block/depth
  identity), Prop 2 at 36 anchors (kernel-definition D3/IsPd against the
  block formulas, both truth values present), the Prop 3 algebraic
  identification with the retired clause's failure indices on the gap
  word, and the horn-containment counterexample word checked eligible,
  H2_V-cofinal, and pd-free.  Any mismatch exits nonzero.
tags: []
sources: []
created: 2026-08-01T09:16:57Z
updated: 2026-08-01T09:32:13Z
---

# spine_potential/L315_reaching_one_iff_kills/leads/anchor_horn_split/evidence

[[spine_potential/L315_reaching_one_iff_kills/leads/anchor_horn_split/_index|..]]

[[spine_potential/L315_reaching_one_iff_kills/leads/anchor_horn_split/evidence/main.py|main.py]]:
the single exit-bound driver.  Prop 1: the block profile equals the
checkpoint-depth sequence over 12 blocks each of ten seeds (120
comparisons).  Prop 2: D3 from the kernel definition — rigorous
truncation \(K=13\,\mathrm{bitlen}(x+1)+10\), justified in the source
from \(2^m(T^mx+1)\le3^m(x+1)\) — against the block formula, and IsPd
from the kernel definition against the block-combinatorial criterion,
at 36 anchors with both truth values present.  Prop 3: the algebraic
identification printed, with the \((j,1)\) gap word's first \(H2_V\)
failure indices at \(V=0,3,23,100\) (blocks \(d_2,d_6,d_{40},d_{168}\)).
Counterexample: the alternating word (\(g_j=1\); \(d_j=1\) odd \(j\),
\(4^{j/2}\) even \(j\)) checked eligible via the exact bound
\(3^{12}>2^{19}\), \(H2_V\)-satisfying at \(V=1\) at every even index,
and pd-free at every anchor, deepest odd offset, and first even offset
in a 40-block horizon with witness margins growing along both parities.
All mismatch counters gate the exit code.

***

A single exit-bound stdlib driver carrying the horn-split lead's finite
support in exact integer arithmetic: the block/depth identity, the
kernel-definition D3/IsPd comparisons, the retired-clause identification
on the gap word, and the horn-containment counterexample. Consistency
evidence for candidate proofs; nothing here promotes a tier.
