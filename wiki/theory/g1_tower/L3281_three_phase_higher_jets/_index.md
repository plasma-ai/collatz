---
name: theory/g1_tower/L3281_three_phase_higher_jets
desc: |
  Partial Fourier packets bound every Hasse jet of the aligned three-phase
  lattice without a concavity assertion or an exact leading cofactor.
tags: []
sources: []
id: L3281
statement: |
  Use the d=1 three-phase determinants and primitive normalization of
  L1464 and L3000. Let n=7b>=7, use shifts a=0,...,n, put
  V*=max_a v2(P_(n,a)(rho)), S_a=2^(V*-v2(P_(n,a)(rho)))P_(n,a),
  and Lambda_n=sum_a Z S_a. Let kappa_0,kappa_1,... be the ordered
  levels 1,1,1,2,2,2,3,4,4,4,5,5,5,6,... . Write
  phi(j)=3u(u+1)/2+r(u+1) for j=3u+r, 0<=r<3, and define
  R_r(a)=2r(r+a)+sum_(i=0)^(r-1) [2(kappa_i-1)+phi(kappa_i)
  -(2/3)1_(3 does not divide kappa_i)
  +(2(r-1-i)+a)kappa_i/3], with R_0(a)=0.
  For 0<=k<=n define
  Gamma_(n,a,k)=R_n(a)-R_(n-k)(a)+sum_(i=n-k)^(n-1) phi(2i+a).
  Every Q in Lambda_n satisfies
  v2(H_k(Q)(rho))>=max(0,V*-Gamma_(n,n,k))>=max(0,V*-k ell_n),
  where H_k(Q) is the kth Hasse derivative, v2(0)=infinity, and
  ell_n=89b^2+45b-4. No full-rank hypothesis is needed. For a>=0,
  Gamma_(n,a,k) is nondecreasing in a and concave in k, and
  Gamma_(n,a,1) is L3001's exact first-jet loss. The assertion also
  holds with multiplier 5 and with either offset sign, using the
  corresponding compatible seed, primitive forms and common precision.
status: proved
tier: 0
depends_on: [L1464, L3000, L3001]
created: 2026-10-26T11:30:00Z
updated: 2026-10-26T11:34:50Z
---

# theory/g1_tower/L3281_three_phase_higher_jets

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3281_three_phase_higher_jets/_proof|_proof]]: Complementary-minor inequalities use partial packets safely, and an
increasing packet-increment formula replaces exact-jet concavity.

[[theory/g1_tower/L3281_three_phase_higher_jets/evidence/_index|evidence/]]: Exact primitive pencils check the packet lower bounds at every Hasse
order, with multiplier and sign controls and a concavity counterexample.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) gives an
all-order inequality, not a formula for the exact higher jets. The last
packet in `R_r(a)` may be incomplete; cancellation can raise a minor's
valuation. No independent review or Lean proof is recorded.

If one positive integer M equals the compatible seed, a polynomial Q
of degree at most n with

    log2||Q||_1+log2 binom(n,k)+(n-k)log2 M < V*-Gamma_(n,n,k)

for every `0<=k<K`, where `1<=K<=n+1`, must have `(X-M)^K` as a factor. This follows because
the bounded Hasse values are ordinary integers. More than `n+1-K`
independent polynomials meeting these bounds would be impossible.
The statement alone does not produce that many short polynomials.

The [[research/spine_potential/g1_tower_kill_l527/normalized_tail/aligned_squarefree|aligned squarefree supplier]]
still needs arithmetic escape at the forced height. The bound preserves
the entire repeated factor at the same bank; it neither removes a root
nor identifies separate finite realizers with an infinite integer orbit.

## Roadmap

The all-order jet inequality is closed at author standing. Exact higher
jet valuations, cofinal full rank of the specified coefficient matrices,
and short repeated-factor escape remain separate open inputs.
