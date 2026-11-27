---
name: theory/g1_tower/L3170_signed_reset_packet_tradeoff
desc: |
  Complete pole cancellation on the three-reset staircase, its remaining
  coefficient cost, and an exact term-count tradeoff from selective splitting.
tags: []
sources: []
id: L3170
statement: |
  Let q>=2, d_i=i+1, A_i=3^d_i, B_i=2^(d_i+1),
  D_i=3 sum_(j<=i)d_j, K_i=3 sum_(j<=i)(d_j+1), D=D_q, K=K_q,
  D_0=K_0=0, h_d=3^d-2^(d+1), and Delta=lcm(h_2,...,h_(q+1)).
  Put U_i=2^K_(i-1)*3^(D-D_i),
  C_i=U_i A_i(A_i^2+A_i B_i+B_i^2), and
  M_i=2^K_i*3^(D-D_i). For any integers t_1,...,t_(q-1), with
  t_0=t_q=0, the affine rows Delta*3^D*Y and
  Delta*(C_i+t_i M_i-t_(i-1)M_(i-1)) have sum Delta*2^K*Y_q,
  where Y_q is obtained from Y by three resets
  f_d(z)=3^d(z+1)/2^(d+1) at each depth 2,...,q+1.
  Their full integer polynomial coefficient gcd is Delta*3^(q+1).
  For a positive integer Y their further evaluated gcd divides out(Y),
  where out(z)=|z|/(2^v2(z)3^v3(z)). If every t_i is 0 or 1,
  all rows are positive after evaluation and their primitive outside-part
  product W satisfies q^(-2)log2 W -> log2(3), uniformly over the
  binary choices for each fixed Y. Thus W>2^K eventually for all these
  choices. Alternatively, with all t_i=0, expand the last t packets
  C_i into their three displayed monomials, for any integer 0<=t<=q.
  The full coefficient gcd is still Delta*3^(q+1), the evaluated gcd
  is exactly 1, the number of terms is q+2t+1, and the primitive outside
  product is out(Y) product_(i<=q-t)(A_i^2+A_i B_i+B_i^2).
  Every coordinate is positive, so no nonempty zero subsum occurs.
  If one Y realizes the prefix with odd exit coordinates, the surviving
  dyadic precision of every binary or selectively split vector is exactly
  K. For fixed positive Y and (q-t)/q -> lambda, the split vector has
  q^(-2)log2 W -> lambda^2 log2(3) and
  q^(-2)log2 H -> (3/2)log2(3), where H is its primitive height.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T06:44:28Z
updated: 2026-10-26T06:44:28Z
---

# theory/g1_tower/L3170_signed_reset_packet_tradeoff

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3170_signed_reset_packet_tradeoff/_proof|_proof]]: Exact signed splitting, all-order content and valuation accounting,
a uniform binary-sweep obstruction, and selective splitting formulas.

[[theory/g1_tower/L3170_signed_reset_packet_tradeoff/evidence/_index|evidence/]]: Exact partial fractions, all content factors, finite clocks, signed
subsums, barycentric coefficients and three control maps.

***

**Standing.** Author-recorded, tier 0. The elementary
[proof](_proof.md) includes full coefficient and evaluation normalization.
The [executable evidence](evidence/_index.md) checks finite identities,
signed transfers, realizers and controls. There is no independent review
or formal verification, and no positive-integer exclusion is claimed.

**Construction.** The starting signed coordinates are those of
[[theory/g1_tower/L3161_contiguous_grouping_obstruction/_index|L3161's
contiguous-grouping obstruction]]. Splitting its leading affine term,
keeping both pieces, and using either adjacent partial-fraction identity
eliminates every fixed-point pole. The original integer is still Y.
This construction lies outside L3161's grouping class and lowers its
quadratic outside-cost constant, but unsplit packets still exceed the
available clock.

**Scope.** The uniform obstruction concerns binary choices between the
two displayed partial-fraction splits. Arbitrary integer transfers have
the asserted algebra and gcd properties; no uniform outside-cost or
nondegeneracy theorem for them is asserted. The selective splitting is
an exact repair of the excessive outside cost. Its term count grows.
The [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/signed_reset_packets|arithmetic application]]
states the missing dimension-dependent S-unit estimate explicitly.
It does not follow from the fixed-term source theorem.

**Integrality.** The polynomial identities and outside-cost asymptotics
do not assume that Y realizes every prefix. The full clock K does
require realization. A different finite realizer at each q changes the
leading factor out(Y) and the height, and supplies no cofinal conclusion.

## Roadmap

The packet identities, normalization and stated asymptotics are closed
at author standing. A growing-term arithmetic estimate, or a different
signed construction with its coefficients, roots and precision fully
charged, remains necessary to exclude the three-reset tape. Such an
exclusion alone would not prove L527.
