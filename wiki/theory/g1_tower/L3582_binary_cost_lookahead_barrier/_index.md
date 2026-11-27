---
name: theory/g1_tower/L3582_binary_cost_lookahead_barrier
desc: Binary-cost minimization has unbounded deep-step drift even with free unlimited multiplicative lookahead, by a projective S-unit argument.
tags: []
sources: []
id: L3582
statement: |
  Let T be the positive shortcut 3x+1 map. For kappa>=0 and positive odd M, let G_kappa(M)=min_{a>=0}(s_2(3^a
  M-1)+kappa*a), with s_2 the binary digit count. Assuming Evertse 1984 Theorem
  1, for every fixed r>=2 and all sufficiently large odd p,
  M_{p,r}=sum_{i=0}^{r-1}2^(pi) satisfies G_kappa(M_{p,r})=r-1 and
  G_kappa(3M_{p,r})=2r-1 simultaneously for all kappa>=0. Consequently
  F_kappa(n)=v2(n+1)+G_kappa((n+1)/2^v2(n+1)) has unbounded positive drift on
  arbitrarily deep odd integers. For every fixed kappa>0, this unbounded-drift
  conclusion also has an elementary proof without the source theorem. The
  eventual threshold is ineffective; no integer H1 counterexample is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T16:38:54Z
updated: 2026-10-26T16:47:02Z
---

# theory/g1_tower/L3582_binary_cost_lookahead_barrier

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3582_binary_cost_lookahead_barrier/_proof|_proof]]: Elementary positive-penalty barrier and projective S-unit argument for free lookahead.

***

**Standing.** Author-recorded, tier 0. The [argument](_proof.md) has not
been independently reviewed or formally verified. Its source premises and
scope are stated explicitly. This is not a proof of L527.

**How to verify.** Read the proof and run the
[[research/spine_potential/g1_tower_kill_l527/finite_boundaries/evidence/_index|shared finite evidence at its declared scope]].
Finite computations do not establish the all-parameter claims.

## Roadmap

The stated proposition is proved at author standing. The
[[research/spine_potential/g1_tower_kill_l527/finite_boundaries/_index|whole-target supplier sketch]] still needs an arithmetic
estimate on one original positive integer H1 orbit. No cofinal H1 supplier
or strictly weaker keystone follows from this proposition.
