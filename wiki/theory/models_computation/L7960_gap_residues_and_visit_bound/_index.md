---
name: theory/models_computation/L7960_gap_residues_and_visit_bound
desc: |
  L7960: Exact signed survivor residues convert a visit-multiplicity bound into sublinear critical gap confinement.
tags: []
sources: []
id: L7960
statement: |
  Put G_A(d)=2*d/3 on 3Z and G_B(d)=floor((4*d+1)/3).
  For any word w=e_1...e_k in {1,2}^k, put s_i=e_1+...+e_i and
  b=#{i:e_i=2}. Its native input domain modulo3^k is the direct sum
  of {0,+3^(i-1)*2^(-s_i),-3^(i-1)*2^(-s_i)} over e_i=2,
  and has exactly3^b classes. Let alpha=log2(3)-1. A critical driver
  has e_i=floor(log2(t*3^i))-floor(log2(t*3^(i-1))) for a phase
  t in [1,2). For every integer M>=1 let T(M) be the maximum
  confined critical-driver path length in {1,...,M}, over all phases. If every integer is visited at most V(M) times
  on each such path, and k=ceil(log_3(M+1)), then
  T(M)<=k-1+V(M)*(k+1)*3^(alpha*k+1). In particular, for any fixed
  c>=0, V(M)=O((log(M+1))^c) would exclude every infinite positive
  critical gap trajectory and give uniform survival length
  O(d^alpha*(log(d+1))^(c+1)) for initial gap d.
status: proved
tier: 0
depends_on: [L7959]
created: 2026-10-27T18:45:00Z
updated: 2026-10-27T18:57:20Z
---

# theory/models_computation/L7960_gap_residues_and_visit_bound

[[theory/models_computation/_index|..]]

[[theory/models_computation/L7960_gap_residues_and_visit_bound/_proof|_proof]]: Native signed-digit residues and the conditional visit-count proof.

***

**Standing.** Author-recorded proof, tier 0. No independent review or
formal verification is claimed.

**Dependency roles.**
[[theory/models_computation/L7959_bounded_ordered_sturmian_cocycles/_index|L7959]]
supplies finiteness of $T(M)$. The [proof](_proof.md) derives the residue
formula and conditional quantitative bound directly from the native maps.
The visit bound is a hypothesis, not an asserted estimate.

**How to verify.** The
[[research/record_depth_duality/evidence/_index|finite evidence]] compares
all residues for every critical factor through length nine with direct
native execution. The quantitative implication has a written proof.

## Roadmap

The formula and conditional implication are closed. The unproved
[[theory/models_computation/L7963_no_aa_gap_cycles/_index|no-AA cycle exclusion]]
would give $V(M)\le4$. Even this consequence is weaker than logarithmic
survival, and does not supply all-wide coverage or FAST.
