---
name: theory/models_computation/L9919_max_newton_reserve
title: "A contracting max reserve with bounded-switch floors"
desc: "Actual Newton carries give a total natural quantizer with exact payment condition and whole-height floor proofs for bounded switch counts."
tags: []
sources: []
id: "L9919"
statement: "On each native arc coset of L9918, define k,B,r and A_B from the entire actual inverse-root history, D=3q-p, M_B=max(D|A_B|,2^B), G_B=k^5(7q/16)^r M_B/q^B, and N_B=min{j>=0:(7/8)^j G_B<=1}. Then M_next<=2M, G_next<=7G/8, and N is total natural and strictly pays an edge exactly when its source G>1. At every nonterminal native state, G>1 is proved for r<=3 in the 243/128 coset, r<=5 for 9/8, and r<=4 in the 2187/2048 coset. No floor for unbounded r is asserted."
status: "proved"
tier: 0
depends_on: ["L9918"]
created: "2026-10-29T00:00:00Z"
updated: 2026-10-29T00:42:45Z
---

# A contracting max reserve with bounded-switch floors

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9919_max_newton_reserve/_proof|_proof]]: Actual Newton carries give a total natural quantizer with exact payment condition and whole-height floor proofs for bounded switch counts.

***

**Statement.** On each native arc coset of L9918, define k,B,r and A_B from the entire actual inverse-root history, D=3q-p, M_B=max(D|A_B|,2^B), G_B=k^5(7q/16)^r M_B/q^B, and N_B=min{j>=0:(7/8)^j G_B<=1}. Then M_next<=2M, G_next<=7G/8, and N is total natural and strictly pays an edge exactly when its source G>1. At every nonterminal native state, G>1 is proved for r<=3 in the 243/128 coset, r<=5 for 9/8, and r<=4 in the 2187/2048 coset. No floor for unbounded r is asserted.

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) and its
finite checks have not received independent examination or Lean verification.
No all-input Collatz rank is asserted.

**Dependency roles.** [[theory/models_computation/L9918_native_arc_dictionary/_index|L9918 supplies actual roots, native domains and the finite-band estimate]].

**How to verify.** Read the proof and run, from the repository root,
`uv run --no-sync python wiki/research/models_computation/nonlinear_divisibility_reserves/inverse_history/newton_reserves/evidence/main.py`.
The [[research/models_computation/nonlinear_divisibility_reserves/inverse_history/newton_reserves/evidence/_index|evidence contract states its exact finite scope]].

## Roadmap

The stated result is closed at author standing. The
[[research/models_computation/nonlinear_divisibility_reserves/inverse_history/newton_reserves/_index|research sketch identifies the unpaid all-input link]].
