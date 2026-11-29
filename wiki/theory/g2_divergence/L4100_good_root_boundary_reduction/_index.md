---
name: theory/g2_divergence/L4100_good_root_boundary_reduction
title: Good roots and the full P5 boundary condition
desc: |
  Exact greedy roots, the 26 local boundary classes, and a quantitative reformulation of full-boundary emptiness.
tags: []
sources: []
id: L4100
statement: |
  Put D={z>=4:v_2(z) in {2,3}}, f_d(z)=(3^d*z+2^d)/2^(d+1),
  and g_d(z)=2^d*(2z-1)/3^d, for d in {2,3}. An inverse is
  admissible when integral and at least four. Let past(z) be the
  maximum total odd count of an inverse history, fut(z) its forward
  P5 time with all anchors in D and the exit block excluded,
  b(z)=floor(log_2 z), and K_b=min{k:3^k>2^(b+1)}.
  The unique maximizing inverse chooses depth three whenever admissible,
  then depth two, and terminates. A boundary passes past(z)>=K_b(z)
  while its maximizing predecessor u fails its own threshold. Its class
  (s,d,kappa,delta,e), where s=past(z)-K_b(z), d=v_2(u),
  kappa=K_b(z)-K_b(u), delta=b(z)-b(u), e=v_2(z), satisfies
  d,e in {2,3}, 0<=kappa<=delta<=1, and 0<=s<d-kappa,
  giving 26 local possibilities. Every full hit, which additionally
  has fut(z)>=b(z)+1, descends to a full boundary hit. Good roots are
  inverse-free points of D other than those divisible by three with
  depth two. Boundary states are in bijection with good roots whose
  forward chain crosses the past threshold before exit. If J_* is
  the first crossing time and Theta(rho)=J_*+b(z_*)+1, then absence
  of all full boundary hits is equivalent to fut(rho)<Theta(rho) for
  every such root. With eta_minus=(2log_2(3)-3)/3 and
  eta_plus=(3log_2(3)-4)/4, this absence implies
  fut(z)<(2+eta_plus)log_2(z+4)+6 for every z in D;
  the bound fut(rho)<=(2+eta_minus)log_2(rho) for every good root
  suffices for that absence. No unconditional future bound is asserted.
status: proved
tier: 0
lean: Collatz.L4100.claim
depends_on: []
created: 2026-10-26T05:59:18Z
updated: 2026-11-25T01:24:40Z
---

# Good roots and the full P5 boundary condition

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4100_good_root_boundary_reduction/_proof|_proof]]: Positive inverse descent gives exact rooted boundary histories and the conditional logarithmic sandwich.

***

**Standing.** Author-recorded proof by Plasma AI, tier 0. The declaration
named in the `lean:` field, `Collatz.L4100.claim`, exists in the Lean corpus
and passes the axiom audit (propext, Classical.choice, Quot.sound; no sorry,
no native_decide). No `Fidelity.lean` pins and no independent whole-statement
fidelity audit of that declaration are retained, and the statement and its
proof have no independent examination, so the tier stays as recorded. The
[proof](_proof.md) is self-contained. It proves a reduction and conditional
bounds, not the absence of full boundary hits.

Use the definitions in the statement, and exclude the first exit block
from future time. A good root is a point with no admissible inverse,
other than a depth-two root divisible by three. Every nontrivial greedy
history starts at a good root. Its first crossing of the past threshold
is the boundary state used in the equivalence.

The [proof](_proof.md) also gives the complete least-residue test for a
backward word. The test must retain positivity, the exact greedy root,
and the endpoint in D. A ternary residue alone is not a boundary.

The result supplies the root reduction in
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/boundary_arithmetic/general_boundaries/_index|the general-boundary proof sketch]].
[[theory/g2_divergence/L4101_finite_history_boundary_lifting/_index|L4101]]
shows that every local class in this reduction still admits every fixed
future cylinder, with arbitrary finite root-prefixes.

## Roadmap

The reduction and conditional logarithmic bounds are complete at author
standing. The required uniform bound on the future of every crossing
root remains open. Equivalence to the full-boundary target gives no
strictly weaker keystone. Its converse from qualitative P5 exclusion
is not proved.

**How to verify.** Read the proof. The three literal benchmarks and the
finite construction checks are recomputed by
[[theory/g2_divergence/L4101_finite_history_boundary_lifting/evidence/_index|the finite-history evidence]].
Those checks do not establish the universal future bound.
