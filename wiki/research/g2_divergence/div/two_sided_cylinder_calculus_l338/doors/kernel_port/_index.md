---
name: research/g2_divergence/div/two_sided_cylinder_calculus_l338/doors/kernel_port
desc: |
  Open door: port the recorded Theorem F Lean artifact into the
  repository lean tree (one-rewrite bridge to the frozen Terras
  map, plus audit-gate registration). Execution belongs to the
  lean lane; until the port lands, L338's kernel-checked standing
  is provenance prose only and its tier 0 rests on _proof.md.
tags: []
sources: []
status: open
created: 2026-07-24T00:44:26Z
updated: 2026-10-07T21:06:06Z
---

# research/g2_divergence/div/two_sided_cylinder_calculus_l338/doors/kernel_port

[[research/g2_divergence/div/two_sided_cylinder_calculus_l338/doors/_index|..]]

***

Status: **open**.

The source records Theorem F as kernel-checked Lean 4 in a
standalone workspace: pure-integer form, repo-pinned toolchain,
axioms exactly [propext, Quot.sound], no sorry / native_decide, and
a bridge lemma to the frozen Terras map in-file. The artifact was
never ported into this repository's lean/ tree or its audit gate.

The door is the port itself: mechanical (the bridge lemma is
written; the work is relocation, toolchain re-pin, and audit-gate
registration), and owned by the lean lane -- this area only records
the target. Until it lands, the claim's kernel history is
provenance prose on the index and the claim's standing (proved,
tier 0, author-recorded) rests on _proof.md and the evidence suite
alone. A landed port would kernel-check part (a) only; it would not
by itself fill the claim's lean field or raise its tier, since tier
2 needs the whole statement in Lean with an independent fidelity
audit (docs/anatomy.md "Tiers").
