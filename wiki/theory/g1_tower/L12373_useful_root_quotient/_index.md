---
name: theory/g1_tower/L12373_useful_root_quotient
desc: Integer actual-root relations divide exactly, and a derivative functional detects useful nonroot quotients.
tags: []
sources: []
id: L12373
statement: |
  Let F be in Z[z], N>=n>=1, C an integer, 0<A<B coprime, w=A/B and D=Bz-A.
  Let K_(n,N) consist of integral pairs (Q,R) with deg Q<=n, deg R<n and
  QF-R divisible by z^N, and let R_(n,N)(C) be its sublattice CQ(w)+R(w)=0.
  Then {U in R_(n,N)(C):Q(w)=0}=D K_(n-1,N).
  For any integer basis U_i=(Q_i,R_i) of a selected sublattice of R_(n,N)(C),
  put e_i=B^n Q_i(w), t_i=B^(n-1)(C Q_i'(w)+R_i'(w)). Both are integral.
  If sum a_i e_i=0, then sum a_i U_i=D W with integral W in K_(n-1,N), and
  sum a_i t_i=B^n(C W_Q(w)+W_R(w)). The quotient is nonroot at C exactly
  when this last integer is nonzero. For a full root basis all such divided
  relations generate all of K_(n-1,N), with no short-lift assertion.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T12:20:23Z
updated: 2026-10-29T12:20:23Z
---

# theory/g1_tower/L12373_useful_root_quotient

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L12373_useful_root_quotient/_proof|_proof]]: Integer actual-root relations divide exactly, and a derivative functional detects useful nonroot quotients.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) and exact
finite evidence support the stated scope. No independent examination or
whole-L527 conclusion is claimed.

**How to verify.** Read the proof and the
[[research/spine_potential/g1_tower_kill_l527/direct_confluence/evidence/_index|declared exact evidence coverage]]. From the repository root run
`uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/direct_confluence/evidence/main.py`.

**Research role.** [[research/spine_potential/g1_tower_kill_l527/direct_confluence/_index|The direct-quotient sketch]] explains
how this result affects the selected nonroot-value construction.

## Roadmap

A quantitative bound for an escaping relation in the actual selected space is open; full generation is not that bound.
