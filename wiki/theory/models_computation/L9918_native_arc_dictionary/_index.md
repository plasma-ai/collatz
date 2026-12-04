---
name: theory/models_computation/L9918_native_arc_dictionary
title: "Actual integer arcs for three native block languages"
desc: "Three literal block systems have exact positive arc coordinates with native cosets, finite inverse roots and qualified nearest-error dictionaries."
tags: []
sources: []
id: "L9918"
statement: "For each native language {1101110,1110110}, {110,101}, and {11110111000,11110110100}, an infinite positive halted-shortcut path is equivalent, after the finite boundary qualifications in the proof, to an infinite positive integer arc qK_next=pK+e_next-e, e in {0,1}, in the respective (p,q,y mod (p-q)) domain (243,128,106), (9,8,unrestricted), or (2187,2048,0), where y=qK-e. The explicit original-integer coordinates and block labels are the table in the proof. Every arc state has a unique finite positive inverse-root history. For coprime p>q>=2 the infinite arc system is equivalent to positive eta with all nearest-integer errors strictly less than 1/p in absolute value; finite prefixes satisfy the corresponding closed bands. This is a dictionary, not an exclusion theorem."
status: "proved"
tier: 0
depends_on: []
created: "2026-10-29T00:00:00Z"
updated: 2026-10-29T00:42:45Z
---

# Actual integer arcs for three native block languages

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9918_native_arc_dictionary/_proof|_proof]]: Three literal block systems have exact positive arc coordinates with native cosets, finite inverse roots and qualified nearest-error dictionaries.

***

**Statement.** For each native language {1101110,1110110}, {110,101}, and {11110111000,11110110100}, an infinite positive halted-shortcut path is equivalent, after the finite boundary qualifications in the proof, to an infinite positive integer arc qK_next=pK+e_next-e, e in {0,1}, in the respective (p,q,y mod (p-q)) domain (243,128,106), (9,8,unrestricted), or (2187,2048,0), where y=qK-e. The explicit original-integer coordinates and block labels are the table in the proof. Every arc state has a unique finite positive inverse-root history. For coprime p>q>=2 the infinite arc system is equivalent to positive eta with all nearest-integer errors strictly less than 1/p in absolute value; finite prefixes satisfy the corresponding closed bands. This is a dictionary, not an exclusion theorem.

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) and its
finite checks have not received independent examination or Lean verification.
No all-input Collatz rank is asserted.



**How to verify.** Read the proof and run, from the repository root,
`uv run --no-sync python wiki/research/models_computation/nonlinear_divisibility_reserves/inverse_history/newton_reserves/evidence/main.py`.
The [[research/models_computation/nonlinear_divisibility_reserves/inverse_history/newton_reserves/evidence/_index|evidence contract states its exact finite scope]].

## Roadmap

The stated result is closed at author standing. The
[[research/models_computation/nonlinear_divisibility_reserves/inverse_history/newton_reserves/_index|research sketch identifies the unpaid all-input link]].
