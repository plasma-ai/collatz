---
name: theory/models_computation/L9910_guarded_root_reserve
title: "A guarded natural reserve isolates its unpaid floor"
desc: "Actual inverse roots give a total nonlinear natural candidate with a proved exit branch and an exact remaining positivity condition."
tags: []
sources: []
id: "L9910"
statement: "For each of the three partial maps of L9908, the allowed predecessor within its positive domain is unique and decreases, defining a total root s and depth B. Put h=bitlen(s), C=100h^2, K=h^2. For the 243/128 map let R=bitlen(u^100)-200B+105r, where r counts changes in the actual inverse history; for the other two let R=bitlen(u^100)-100B. Write X=R+C. The natural function [X]_+ pays strictly on an edge if and only if X is positive at its source. Run the bounded period check of L9908 at s. If it exits after L blocks, set S(u)=C+L-B; otherwise set S(u)=[X]_+. This S is total and natural. Its exit branch pays exactly one on every edge, no edge crosses branches, and it pays on all remaining edges if and only if X>=1 at every nonterminal source whose root check fails. No such all-input positivity is asserted. On roots s_j=88+31104*2^j, j>=7, of the first map, S(s_j)=100bitlen(s_j)^2+1."
status: "proved"
tier: 0
depends_on: ["L9908", "L9907"]
created: "2026-10-28T00:00:00Z"
updated: 2026-10-28T21:45:32Z
---

# A guarded natural reserve isolates its unpaid floor

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9910_guarded_root_reserve/_proof|_proof]]: Actual inverse roots give a total nonlinear natural candidate with a proved exit branch and an exact remaining positivity condition.

***

**Statement.** For each of the three partial maps of L9908, the allowed predecessor within its positive domain is unique and decreases, defining a total root s and depth B. Put h=bitlen(s), C=100h^2, K=h^2. For the 243/128 map let R=bitlen(u^100)-200B+105r, where r counts changes in the actual inverse history; for the other two let R=bitlen(u^100)-100B. Write X=R+C. The natural function [X]_+ pays strictly on an edge if and only if X is positive at its source. Run the bounded period check of L9908 at s. If it exits after L blocks, set S(u)=C+L-B; otherwise set S(u)=[X]_+. This S is total and natural. Its exit branch pays exactly one on every edge, no edge crosses branches, and it pays on all remaining edges if and only if X>=1 at every nonterminal source whose root check fails. No such all-input positivity is asserted. On roots s_j=88+31104*2^j, j>=7, of the first map, S(s_j)=100bitlen(s_j)^2+1.

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) has not
received independent examination or Lean verification. The stated scope
does not establish a global Collatz rank.

**Dependency roles.** [[theory/models_computation/L9908_periodic_prefix_valuation/_index|L9908 proves totality of the root period check]]; [[theory/models_computation/L9907_integer_switch_clock/_index|L9907 supplies raw payment on the 243/128 domain]].

**How to verify.** Read the proof. From the repository root run
`uv run --no-sync python wiki/research/models_computation/nonlinear_divisibility_reserves/inverse_history/evidence/main.py`.
The [[research/models_computation/nonlinear_divisibility_reserves/inverse_history/evidence/_index|evidence contract specifies the finite coverage and exact retained inputs]].

## Roadmap

The stated result is closed at author standing. Its role and the remaining
payment obligations are in the [[research/models_computation/nonlinear_divisibility_reserves/inverse_history/_index|inverse-history research sketch]].
