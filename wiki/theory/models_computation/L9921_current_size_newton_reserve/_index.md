---
name: theory/models_computation/L9921_current_size_newton_reserve
title: "Current-size Newton reserves have a floor and guarded payment"
desc: "A current-size envelope has an unconditional positive floor and guarded descent; its 9/8 global payment fails at a literal native edge."
tags: []
sources: []
id: "L9921"
statement: "With actual-root data from L9919, put P_B=C K_B^m M_B/q^B and T_B=J_(7/8)(P_B). For (p,q,m,C,S) equal to (243,128,7,2,4), (9,8,12,5,8), or (2187,2048,106,2,4), P_B>1 on every finite positive native history, and each edge with M_B>=S*2^B satisfies P_next<7P_B/8 and hence strict T descent. Global T descent is false for 9/8: the actual root (236860864,0) has the literal block edge 10939210859 to 12306612217 at depths 9 and 10 with T=1747 at both ends. Global payment for the other two native cosets is not asserted."
status: "proved"
tier: 0
depends_on: ["L9919", "L9918"]
created: "2026-10-29T00:00:00Z"
updated: 2026-10-29T00:42:45Z
---

# Current-size Newton reserves have a floor and guarded payment

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9921_current_size_newton_reserve/_proof|_proof]]: A current-size envelope has an unconditional positive floor and guarded descent; its 9/8 global payment fails at a literal native edge.

***

**Statement.** With actual-root data from L9919, put P_B=C K_B^m M_B/q^B and T_B=J_(7/8)(P_B). For (p,q,m,C,S) equal to (243,128,7,2,4), (9,8,12,5,8), or (2187,2048,106,2,4), P_B>1 on every finite positive native history, and each edge with M_B>=S*2^B satisfies P_next<7P_B/8 and hence strict T descent. Global T descent is false for 9/8: the actual root (236860864,0) has the literal block edge 10939210859 to 12306612217 at depths 9 and 10 with T=1747 at both ends. Global payment for the other two native cosets is not asserted.

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) and its
finite checks have not received independent examination or Lean verification.
No all-input Collatz rank is asserted.

**Dependency roles.** [[theory/models_computation/L9919_max_newton_reserve/_index|L9919 supplies the carry envelope and quantizer]]. [[theory/models_computation/L9918_native_arc_dictionary/_index|L9918 supplies the finite band and original-integer coordinates]].

**How to verify.** Read the proof and run, from the repository root,
`uv run --no-sync python wiki/research/models_computation/nonlinear_divisibility_reserves/inverse_history/newton_reserves/evidence/main.py`.
The [[research/models_computation/nonlinear_divisibility_reserves/inverse_history/newton_reserves/evidence/_index|evidence contract states its exact finite scope]].

## Roadmap

The stated result is closed at author standing. The
[[research/models_computation/nonlinear_divisibility_reserves/inverse_history/newton_reserves/_index|research sketch identifies the unpaid all-input link]].
