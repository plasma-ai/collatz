---
name: theory/g1_tower/L3843_thin_comparison_separation
desc: Thin geometric rows satisfy the one-sided upper limit but defeat a uniform linear-per-term loss to one fixed-dimensional comparison.
tags: []
sources: []
id: L3843
statement: |
  All logarithms are base two. For q=3 (or q=5 where explicitly
  stated), out_q(n) removes every factor of 2 and q from |n|. For nonzero
  integer inputs x_i of nonzero sum z, include -z, divide by the full gcd g,
  and set H=max |x_i/g| including the endpoint, W=product out_q(x_i/g)
  including the endpoint, R=H/W and Phi=log R. Nondegenerate means that
  the full zero relation has no nonempty proper zero subsum.

  Assume the fixed-three-coordinate upper premise
  Phi<=epsilon log H+C_3(epsilon) for every epsilon>0.
  For C=2^a-3^b>0, a,b positive, and n>=1, the geometric strict row
  2^(an)=3^(bn)+sum_(k=0..n-1) C 2^(ak)3^(b(n-1-k)) has
  source coefficient one, N=an, m=n, log H=N and
  Phi=n f(a,b), f(a,b)=log(2^a/C). It has a coherent prefix tree
  with J=0 and summed log heights N, and f(a,b)/a tends to zero
  uniformly as a tends to infinity. Nevertheless, for any one fixed
  comparison class satisfying Phi_cmp<=epsilon h_cmp+C_cmp(epsilon),
  there exists a thin sequence of these rows such that, for all fixed
  finite kappa,A,B with kappa>0, eventually no member of that class
  with h_cmp<=kappa N has Phi_cmp>=Phi_original-A m-B.
  For the class of L3838 take h_cmp=log T+log H_c. The sequence
  has m/N tending to zero and Phi/N tending to zero; it is not
  asserted to come from an actual orbit or to have a fixed positive
  linear Phi margin. It does not refute H1-only preservation.
status: proved
tier: 0
depends_on: [L1452, L3838]
created: 2026-10-27T17:50:00Z
updated: 2026-10-27T17:53:11Z
---

# theory/g1_tower/L3843_thin_comparison_separation

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3843_thin_comparison_separation/_proof|_proof]]: Proof, finite scope and open application of L3843.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md)
retains the construction, its hypotheses and its limits. No independent
verification or proof of L527 is asserted.

The [[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/coherent_transport/_index|coherent transport sketch]] explains its role in
the remaining whole-target gap. The [[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/coherent_transport/evidence/_index|exact evidence]]
regenerates the finite witnesses and checks both control charts.

## Roadmap

The stated result is complete at author standing. Cofinal preservation
with a useful upper consumer and a ranked source assignment remain open.
