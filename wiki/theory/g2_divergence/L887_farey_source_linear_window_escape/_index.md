---
name: theory/g2_divergence/L887_farey_source_linear_window_escape
desc: |
  L887: signed Farey-source residues escape every fixed finite set
  uniformly over physical addresses and three-shifts of size O(K).
  An outside-S gcd argument retains all exceptional translates.
  Every rotated mechanical event with bounded repetition and lift
  is excluded at growing conductor; event supply remains open.
tags: []
sources: []
id: L887
statement: |
  Put alpha=log_2(3). Let positive integer parents u=(A_u,K_u),
  v=(A_v,K_v) satisfy A_u K_v-A_v K_u=-1 and
  1<=A_u/K_u<alpha<A_v/K_v<=2. Set (A,K)=u+v,
  delta=2^A-3^K, D=|delta|>1 and p=2^(A_u)-3^(K_u).
  The integers 2,3,p are units modulo D. For s in {-1,+1}
  and j,kappa in Z define z(s,j,kappa) as the representative in
  {1,...,D-1} of s*3^(K_u-1+kappa)*p^(-1)*2^(-j) modulo D;
  negative powers mean inverses. For every real M>0 and integer C>=1
  there exists K_0(M,C) such that for every such pair of parents with
  K>=K_0(M,C), both signs and all |j|<=M*K, |kappa|<=M*K,
  one has z(s,j,kappa)>C. No effective K_0 is asserted.
  Consequently, fix integers R,C>=1. If w is the length-A lower
  mechanical binary word with ones at floor(iA/K), 0<=i<K,
  and w_a is any cyclic rotation obtained by moving a prefix of
  length 0<=a<A and weight k_a to the end, there is a bound on K
  for every actual positive shortcut prefix w_a^r with 1<=r<=R
  and signed integer lift y=(delta*x-S(w_a))/2^(r*A) satisfying
  1<=|y|<=C. For growing K with |y|<D its literal left inverse
  address is j=(r-1)*A+1+a, sign s=sign(y), and kappa=k_a;
  the three-point window [j-1,j+1] has a minimum tending to infinity,
  uniformly in r<=R and a. The original right anchor and its window
  translate together by A_u. No event inventory or unbounded-r
  conclusion is asserted. [map: T for the consequence]
status: proved
tier: 0
depends_on: [L328, L884]
created: 2026-10-21T05:17:07Z
updated: 2026-10-21T05:17:07Z
---

# theory/g2_divergence/L887_farey_source_linear_window_escape

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L887_farey_source_linear_window_escape/_proof|_proof]]: Outside-S divisibility, escape of the four parent coordinates,
coprimality on every dominant translated subtorus, and dimension
descent prove a qualitative floor on all fixed linear address boxes.

[[theory/g2_divergence/L887_farey_source_linear_window_escape/evidence/_index|evidence/]]: Exact finite checks of signed polynomial divisibility, negative shifts,
mechanical rotations, original right/left anchors and positive actual
prefixes. No finite check asserts the limiting gcd theorem.

***

**Standing.** Author-recorded by Plasma AI, tier 0. The
[proof](_proof.md) applies the published outside-S gcd theorem,
[[../library/levin_2019_gcd_vojta_blowups/_index|Levin 2019,
Theorem 3.2]], with its exceptional translates retained. It proves
their elimination for this family, including after restriction to
translated subtori. No independent verification or effective threshold
is claimed. The source boundary is stated in the proof.

**Dependency roles.**
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328's
tier-1 irrationality measure]] makes log D asymptotic to K log 3.
[[theory/g2_divergence/L884_source_sensitive_inverse_window_floor/_index|L884's
author-recorded mechanical transport]] supplies the Wronskian and
same-address identity used by the consequence. Only that elementary
part of L884 is consumed, not its Bugeaud--Laurent estimate.

**Conventions.** For a binary word v of length B and weight J, S(v)
is the integer in F_v(x)=(3^J x+S(v))/2^B. The shortcut map is
T(x)=(3x+1)/2 at odd x and x/2 at even x. A rotation is a rotation
of the binary letters, so its first letter may be zero. No address is
reduced modulo a multiplicative order. Inverse index j corresponds
to physical doubling exponent -j; the center is strictly inside the
displayed three-point window.

**Scope.** This is a qualitative consumer for all fixed linear
address/shift boxes. L884 retains an explicit floor and a constructive
cover on its smaller family. The present proof supplies neither an
algorithmic threshold nor a floor for arbitrary growing address/K.
For any supplied growing family of rotated mechanical events with one
nonzero lift bound, the repetition counts must tend to infinity.
The [[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/linear_window_gcd/_index|fixed-orbit
proof map]] explains why this does not produce such an event family
or exclude the remaining DEEP or SAT cases.

**How to verify.** Read the subgroup-escape and restricted-coprimality
arguments in the proof, then from the repository root run:

```sh
uv run --no-sync python wiki/theory/g2_divergence/L887_farey_source_linear_window_escape/evidence/main.py
```

The finite controls check the exact congruences, signed shifts,
rotation transport and positive realization. They do not verify the
published gcd theorem, exceptional-set argument, or limiting floor.

## Roadmap

The stated arithmetic implication has no open obligation at author
standing. Its use for CARRY still requires actual common-cofinal events
and one lift ceiling; unbounded repetition and the mechanical-avoiding
complement remain open in the linked proof map.
