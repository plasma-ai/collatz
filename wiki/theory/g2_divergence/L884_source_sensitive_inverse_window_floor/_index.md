---
name: theory/g2_divergence/L884_source_sensitive_inverse_window_floor
desc: |
  L884: a source-sensitive 3-adic quotient gives an explicit inverse-window
  floor. It grows uniformly on near-critical Farey brackets with the
  specified three-shifts. Fixed binary cell rules construct the signed
  bilateral digits and covers on a growing graph; no orbit inventory follows.
tags: []
sources: []
id: L884
statement: |
  Let A>=K>=1, delta=2^A-3^K, D=|delta|>1, and p a signed integer
  with P=|p|>1 and gcd(P,6D)=1. For s in {+1,-1}, 0<=beta<K and
  every integer j set b=[s3^beta p^(-1)]_D and z_j=[b2^(-j)]_D,
  with canonical representatives in (0,D). For integers a<=b_0 put
  h=max(0,b_0-A), ell=K-beta, M=2^h p3^ell,
  N=2^h P3^ell+2^(A+h-a), B=max(|a-h|,|b_0-h|),
  T=max(12,1+bit(B+1)), R=floor((ell-1)/(72T^2)), where
  bit(n)=floor(log_2 n)+1 for n>=1. Put F=1 if R<2 and otherwise
  F=max(1,ceil(2^R D/N)). Then z_j>=F for all a<=j<=b_0.
  The integer quotient q_j=(M z_j-s2^(A+h-j))/delta satisfies
  |q_j|<=Nz_j/D, v_3(q_j2^(j-h)+s)>=ell, q_j2^(j-h)+s!=0,
  and q_(j+1)=(q_j+sign(delta)M(z_j mod 2))/2 within that window.
  The valuation is the rational 3-adic valuation normalized by v_3(3)=1.
  In particular, let u=(A_u,K_u), v=(A_v,K_v) satisfy
  A_u K_v-A_v K_u=-1 and
  1<=A_u/K_u<log_2(3)<A_v/K_v<=2. Set (A,K)=u+v,
  p=delta_u=2^(A_u)-3^(K_u), assume |delta_u|>1 and D>1,
  beta=K_u-1+kappa with 0<=kappa<=floor(K_v/2), and J=[0,A+2]
  intersected with the integers. Then the displayed F tends to infinity
  as K tends to infinity, uniformly in kappa and both signs.
  From the two lower mechanical source words, s and kappa, fixed binary
  addition/borrow, shifting, selection and three-state division rules
  construct b, the bilateral digits theta_j=z_j mod 2 for every finite
  requested range, and a row-zero determinant cover of J with length
  L=min{l>=1:D/2^l<=F}. The cover floor ceil(D/2^L) is at least F/2.
  Each cell relation has graph radius one and an alphabet independent
  of all coordinates and orders; graph width and latency grow, and this
  is not a bounded-total-state machine or ordinary-wall substitution.
  More generally the same cell rules construct either signed parent
  anchor [sigma 3^gamma delta_parent^(-1)]_D, for every integer gamma,
  and its bilateral finite digit ranges on any positive unimodular cell
  with A_i>=K_i>=1 and D>1; this construction alone asserts no floor.
  For an actual positive prefix w(A,K)^r with signed lift
  y=(delta x-S(w))/2^(rA), 0<|y|<D, and s=sign(y), the kappa=0
  left anchor represents |y| at the unreduced inverse address
  j_L=(r-1)A+1. The original right anchor
  b_R=[-s3^(K-1)delta_v^(-1)]_D equals [2^(A_u)b]_D and represents
  the same |y| at j_R=j_L+A_u. For r=1,2 these addresses are strictly
  inside [0,A+2] and its translate by A_u, respectively. No cofinal
  event inventory, common lift bound or conclusion about L528 is asserted.
status: proved
tier: 0
depends_on: [L328]
created: 2026-10-21T02:00:28Z
updated: 2026-10-21T02:00:28Z
---

# theory/g2_divergence/L884_source_sensitive_inverse_window_floor

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L884_source_sensitive_inverse_window_floor/_proof|_proof]]: Exact quotient invariant, a Bugeaud--Laurent specialization including
dependent and zero cases, polynomial height control from L328, and
mechanical source transport for the uniform inverse-window floor.

[[theory/g2_divergence/L884_source_sensitive_inverse_window_floor/evidence/_index|evidence/]]: Exact source quotient, signed physical transport, fixed-cell anchor and
bilateral cover controls, including one large arithmetic certificate.
The proof, not these finite controls, establishes the uniform theorem.

[[theory/g2_divergence/L884_source_sensitive_inverse_window_floor/source_code|source_code]]: Fixed binary cell rules construct every signed parent anchor, arbitrary
three-shifts and bilateral boundary digits from the two source words.
The source-window floor then supplies row-zero covers on a growing graph,
with no target order, inverse table or target digit as an input.

***

**Standing.** Author-recorded proof by Plasma AI, tier 0. The
[proof](_proof.md) imports Bugeaud--Laurent Theorem 3 as published and
uses [[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]], tier 1,
for effective irrationality. The source read boundary is explicit in
the proof. Neither the author's finite controls nor this filing is an
independent verification. The [cell construction](source_code.md) is an
elementary algorithm on a growing graph.

**Conventions and scope.** The binary shortcut map is
T(x)=(3x+1)/2 for odd x and x/2 for even x. The lower mechanical
word has ones at floor(iA/K), 0<=i<K, and S(w) is its affine
carry: T^A(x)=(3^K x+S(w))/2^A when those branches occur.
Inverse index j corresponds to physical doubling exponent -j. All
indices stay unreduced. The 3-adic quotient is divided as an exact
integer; no nonunit division over Z/2^q is used.

This is a uniform floor and a nonzero-cover construction for the stated
arithmetic family. The
[[research/g2_divergence/coset_minimum_reduction_l568/leads/number_wall_certificates/state_reopen/source_windows|consumer account]]
keeps the phase restrictions, exact large certificate, failed renewal,
and the unproved selection of actual events. In particular r>=3 is
outside these windows, and cropping generally enlarges the lift.

**How to verify.** From the repository root, run:

```sh
uv run --no-sync python wiki/theory/g2_divergence/L884_source_sensitive_inverse_window_floor/evidence/main.py
```

The driver runs the maintained exact source-window and cell controls,
including the large integer certificate. It writes no files. The finite
checks establish neither the imported theorem nor the universal growth
argument; those are the proof's mathematical inputs and conclusions.

## Roadmap

The stated floor and enlarged-coordinate construction have no open
proof obligation at author standing. To use them in the global CARRY
joint requires a common cofinal event family with bounded nonzero
signed lifts and these exact physical windows. That selection remains
open in the
[[research/g2_divergence/coset_minimum_reduction_l568/leads/number_wall_certificates/state_reopen/_index|carry-sensitive cover sketch]].
[[theory/g2_divergence/L885_signed_lift_parent_continuation/_index|L885]]
gives an alternative pointwise condition at arbitrary repetition count;
it does not assert that its continuations occur.
