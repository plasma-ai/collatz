---
name: theory/g1_tower/L3322_relaxed_monomial_images
desc: |
  Two literal monomial truncations give cofinal full congruence images
  after odd saturation at explicit relaxed contacts, without a price bound.
tags: []
sources: []
id: L3322
statement: |
  Let Phi(Z)=sum_(i>=0) c_i Z^(p_i), where 0<=p_0<p_1<... are integers,
  c_i are nonzero integers and G_i=v2(c_i) satisfy 0<=G_i<G_(i+1).
  Fix an odd positive integer a, an integer k>=0, xi=2/a and
  alpha=xi^k Phi_2(xi). For every j>=1 put t=p_(j+1)-p_j,
  L=p_(j+1), D=max(p_j,p_(j-1)+t,t) and W=k+L+G_j.
  The pairs (A_0,B_0)=(sum_(i<=j)c_i Z^(p_i),1) and
  (A_1,B_1)=(Z^t sum_(i<j)c_i Z^(p_i),Z^t) have degrees at most D<L
  and satisfy B_h Phi-A_h=O(Z^L). Under the integer evaluation
  (u_h,v_h)=(a^(D+k)B_h(xi),2^k a^D A_h(xi)), the odd saturation
  of the Z-span of these two rows is exactly
  Lambda_W(alpha)={(u,v) in Z^2:v-alpha u in 2^W Z_2}.
  In particular these explicit source submodules have full congruence
  images at precisions W tending to infinity.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T10:00:00Z
updated: 2026-10-28T10:15:41Z
---

# theory/g1_tower/L3322_relaxed_monomial_images

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3322_relaxed_monomial_images/_proof|_proof]]: Exact omitted-term orders and a two-row determinant identify the
odd-saturated monomial image with its full scalar congruence lattice.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) establishes
the contact, exact residual orders, determinant and lattice equality
for every stated index. Odd saturation means
$(E\otimes\mathbb Z_{(2)})\cap\mathbb Z^2$, where odd denominators are
allowed in the coefficient lifts.

**Scope.** Literal reset coefficients
$c_i=(2^{g_i}-1)2^{G_i}$, with $G_{i+1}-G_i=g_i>0$, satisfy the
coefficient hypothesis. The construction also applies to the cyclic
seed-seven source; it does not exclude that root. For quadratic supports
the contact ratio $L/D$ tends to one. No forced-contact conclusion,
squarefree supplier, short coefficient norm or cofinal positive-price
bound is asserted.

The algebra applies to every stated odd multiplier, including five.
Negating all source coefficients transports the image statement as well;
the positive, nonzero integer consumer requires its own bank sign.
Thus the image theorem alone distinguishes neither the multiplier-three
problem from multiplier five nor a positive bank from its sign control.

The
[[research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/full_fibers/priced_images/joint_sources/_index|joint-source construction]]
combines these images through equal denominator evaluations. The separate
price boundary is described by
[[theory/g1_tower/L3321_fixed_value_filtration/_index|L3321's characterization of positive congruence price]].

**Verification.** The infinite statement follows from the written proof.
The [finite evidence](../../../research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/full_fibers/priced_images/joint_sources/evidence/_index.md)
reconstructs the source rows, their odd lifts and the literal, cyclic and
multiplier controls; it does not turn its finite grid into the theorem.

## Roadmap

The stated image equality is complete. Bounding its positive price using
actual source arithmetic, and transferring a formal-family bound to
arbitrary H1 words, remain separate obligations toward L527.
