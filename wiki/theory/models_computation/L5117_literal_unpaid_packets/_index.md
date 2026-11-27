---
name: theory/models_computation/L5117_literal_unpaid_packets
title: "L5117: arbitrary unpaid packets in the literal source tree"
desc: "Below every finite return prefix, an adjustable return installs any finite tail without increasing the least admissible positive source."
tags: []
sources: []
id: L5117
statement: >-
  Let T(n)=n/2 for even positive n and T(n)=(3n+1)/2 for odd
  positive n. For h>=3 let w_h be the literal shortcut word
  OOE O^h E. For each finite word a over the alphabet {3,4,...},
  including the empty word, let R_a be the least positive integer
  n not congruent to 2 modulo 3 whose T orbit follows the
  concatenated words w_h indexed by a and ends at an integer
  congruent to 3 modulo 8. For every pair of finite words v,u
  there exists an integer h>=3 such that R_(v,h,u')=R_(v,h)
  for every prefix u' of u. The one positive integer R_(v,h)
  realizes the whole concatenation and no value of that orbit
  prefix is smaller than R_(v,h). If v is empty and t is the
  total shortcut length of u, one may choose h=3 modulo 36,
  h<36*2^t, and R_(h)=(85*2^(h+3)-13)/9.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T13:05:14Z
updated: 2026-10-26T13:28:19Z
---

# L5117: arbitrary unpaid packets in the literal source tree

[[theory/models_computation/_index|..]]

[[theory/models_computation/L5117_literal_unpaid_packets/_proof|_proof]]: Exact source cylinders and binary power lifting install arbitrary finite unpaid tails below every prefix.

***

The [proof](_proof.md) keeps the complete parity word, the initial
unit condition, and the least admissible ordinary positive integer.
It refutes every fixed bound on how many returns can occur before
that least source increases, even below a prescribed finite prefix.

The adjustable return parameter h is unbounded. The statement does
not settle the bounded alphabet {3,4}, and its source may depend on
the desired finite tail. It produces no infinite orbit from one
fixed positive integer. A charge depending on h, on the earlier
increase of the least source, or on the original integer remains
outside this obstruction.

The
[[research/models_computation/exact_invariants_and_burst_ranks/rational_shadows/_index|rational-shadow argument tests a cumulative payment at one fixed source]];
this theorem rules out its uniform packet-length supplier. It does
not supply or refute the full cumulative budget.

## Verification

The proof is author-recorded, tier 0. It reconstructs the return
formulas and the binary subgroup calculation without external
premises. No independent mathematical verification is claimed.

From the repository root:

    uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/rational_shadows/evidence/main.py

The
[[research/models_computation/exact_invariants_and_burst_ranks/rational_shadows/evidence/_index|shared exact evidence checks finite packet certificates]]
uses modular powers for the large exponents, materializes the first
two distinguished sources, and checks prefix-localized examples.
The universal quantifiers rest on the proof, not on the finite panel.

## Roadmap

The stated obstruction is proved at author standing. The related
research retains the unsupplied budget for changing words at one
fixed positive source; finite source-dependent packets are not
settled by this theorem.
