---
name: theory/models_computation/source_elimination/L10015_binary_block_repetition
desc: "Positive survivors of the 243/128 two-residue map obey strict rational-power windows and a linear factor-complexity lower bound; the converse retains residue and window data."
tags: []
sources: []
id: "L10015"
statement: "Let p=243, q=128, d=p-q=115 and alpha=p/q. A positive integral survivor h_(n+1)=(p*h_n+d*epsilon_n)/q, h_n=-epsilon_n modulo q, h_0=106 modulo 115, epsilon_n in {0,1}, has h_n=floor(xi*alpha^n) for xi>0. Writing theta_n=xi*alpha^n-h_n, one has 0<theta_n<q/p when epsilon_n=0 and d/p<theta_n<1 when epsilon_n=1, and |xi*alpha^n/q-(h_n+epsilon_n)/q|<1/p. Conversely the floor formula, positivity of h_0, its residue 106 modulo 115, the residues h_n=-epsilon_n modulo q and those strict windows imply the survivor recurrence. Equal length-L epsilon factors starting at i<j imply q^L divides h_j-h_i and j>(L log q-log(h_0+1))/log alpha. Consequently their factor complexity satisfies liminf P(L)/L>=log q/log alpha."
status: "proved"
depends_on: ["L10011"]
tier: 0
created: "2026-10-28T18:05:00Z"
updated: 2026-10-28T18:11:13Z
---

# theory/models_computation/source_elimination/L10015_binary_block_repetition

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L10015_binary_block_repetition/_proof|_proof]]: Positive survivors of the 243/128 two-residue map obey strict rational-power windows and a linear factor-complexity lower bound; the converse retains residue and window data.

***

Let p=243, q=128, d=p-q=115 and alpha=p/q. A positive integral survivor h_(n+1)=(p*h_n+d*epsilon_n)/q, h_n=-epsilon_n modulo q, h_0=106 modulo 115, epsilon_n in {0,1}, has h_n=floor(xi*alpha^n) for xi>0. Writing theta_n=xi*alpha^n-h_n, one has 0<theta_n<q/p when epsilon_n=0 and d/p<theta_n<1 when epsilon_n=1, and |xi*alpha^n/q-(h_n+epsilon_n)/q|<1/p. Conversely the floor formula, positivity of h_0, its residue 106 modulo 115, the residues h_n=-epsilon_n modulo q and those strict windows imply the survivor recurrence. Equal length-L epsilon factors starting at i<j imply q^L divides h_j-h_i and j>(L log q-log(h_0+1))/log alpha. Consequently their factor complexity satisfies liminf P(L)/L>=log q/log alpha.


This is a necessary restriction on a hypothetical aperiodic positive
survivor. It does not prove the open GE_bin exclusion, nor an embedding
of every such survivor into the L5511 family. The common evidence
recomputes all least lifts through depth 16 and checks the transported
divisibilities on finite actual lifts; it does not test an infinite
survivor.

**Conventions.** All recurrence and window conditions hold at every
integer clock n>=0. The factor complexity P(L) counts distinct length-L
contiguous words occurring in the infinite epsilon sequence. Logarithms
use any one fixed base greater than 1.


The [proof](_proof.md) is author-recorded, tier 0, with no independent
adversarial verification. The
[[research/models_computation/recursive_source_guards/changing_centers/continuation/payment_limits/evidence/_index|common evidence]] recomputes its finite
certificates. The
[[research/models_computation/recursive_source_guards/changing_centers/continuation/payment_limits/_index|payment analysis]] states its role and limits in the
conditional fixed-original argument.

## Roadmap

- [ ] Obtain independent scrutiny before treating this as a settled premise of a candidate solution.
