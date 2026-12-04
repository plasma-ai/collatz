---
name: theory/g0_cycles/L8570_normalized_primitive_gluing
desc: "Actual normalized cancellation with at most three active labels gives an original strict member."
tags: []
sources: []
id: "L8570"
statement: "Let T1,T2 be original canonical forms on one literal positive rational source x_i=n_i/D with D prime to six. Suppose their distinct norms differ by less than two. If the actual normalized difference vector has two active labels, or has three active labels whose heights are not all equal, then an original primitive canonical form or ordinary pair has norm below one. Unequal actual normalizers are allowed."
status: "proved"
tier: 0
depends_on: []
created: "2026-10-28T02:15:00Z"
updated: 2026-10-28T02:20:58Z
---

# theory/g0_cycles/L8570_normalized_primitive_gluing

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L8570_normalized_primitive_gluing/_proof|_proof]]: Actual normalized cancellation with at most three active labels gives an original strict member.

***

Let T1,T2 be original canonical forms on one literal positive rational source x_i=n_i/D with D prime to six. Suppose their distinct norms differ by less than two. If the actual normalized difference vector has two active labels, or has three active labels whose heights are not all equal, then an original primitive canonical form or ordinary pair has norm below one. Unequal actual normalizers are allowed.

[[theory/g0_cycles/L8570_normalized_primitive_gluing/_proof|The author argument]] supplies the exact hypotheses and deductions. Standing: author-recorded, tier 0; no independent verification, whole-target proof or asymptotic computational certificate is asserted.

## Roadmap

The stated argument is complete at author scope. Its precise limitations and the remaining full-supplier and integer-cycle gaps are retained in the research sketch.

[[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/_index|The one-drop research sketch]] places this result in the strict-or-close route decision. [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/evidence/_index|The exact finite replay]] preserves the required inputs and distinguishes proof arithmetic from finite tests. From the repository root:

```sh
uv run --no-sync python wiki/research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/evidence/main.py
```
