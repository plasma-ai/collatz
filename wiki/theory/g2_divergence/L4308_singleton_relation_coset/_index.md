---
name: theory/g2_divergence/L4308_singleton_relation_coset
title: Complete genuine relation coset at a singleton first split
desc: |
  A first split isolating one cut gives an exact affine coset, with integer spacing from minors and complete numerical content.
tags: []
sources: []
id: L4308
statement: |
  Let z_t be one positive integer shifted shortcut 3x+1 orbit,
  2^t z_t=3^O_t z_0+E_t, and let tau_i be finitely many distinct
  cuts with distinct values, N=max tau_i. Let K be the integer
  relations satisfying sum c_i=sum c_i z_(tau_i)=0, and suppose the
  first-coordinate map lambda(c)=sum c_i 3^O_(tau_i)2^(N-tau_i)
  has nonzero image dZ, d>0. Choose c_* with lambda(c_*)=d and
  put K0=ker(lambda|K). Suppose the first mismatch of the common
  futures is at k and isolates cut i. Put L=N+k, s=tau_i+k,
  W=((2*3^O_s)2^(L-s),(2E_s-2^s)2^(L-s)),
  r=(c_*)_i, q=gcd{c_i:c in K0}, o=the common k-bit odd count.
  Put epsilon=1,beta=1 for an even singleton value, and
  epsilon=-1,beta=3 otherwise; a=beta*3^o*d.
  The complete first-shift polynomials from lambda(c)=d at shift
  k+1 are exactly a(1,-z_0)+epsilon*(r+qj)W, j in Z.
  Their evaluations are nonzero exactly when r+qj!=0, and then
  k+1 is the first nonzero shift and the exact raw valuation is
  L+v2(r+qj). Both r and q are even. If Delta is the gcd of the
  three-by-three minors of columns (1,3^O_(tau_i)2^(N-tau_i),
  E_(tau_i)2^(N-tau_i)), Delta_del the gcd after deleting i
  (zero for rank below three), and g_z the gcd of the value
  differences, then d=Delta/(2^N*g_z) and q=Delta_del/Delta.
  When q>0, the deletion kernel multiplier d_del at scale N is
  d*q/gcd(q,r). Write W=g_W(P,Q), gcd(P,Q)=1, choose
  alpha*P+eta*Q=1, and put nu=P*z_0+Q and u=alpha-eta*z_0.
  Full coefficient content is exactly
  gcd(a*u+epsilon*g_W*(r+qj),a*nu).
  No selected-height or unbounded-surplus conclusion is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T18:15:00Z
updated: 2026-10-26T18:25:23Z
---

# Complete genuine relation coset at a singleton first split

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4308_singleton_relation_coset/_proof|_proof]]: Complete author proof of the first-split coset, saturated minors, deletion index and full numerical content.

***

**Standing.** Complete author-recorded proof, tier 0. No independent
whole-statement review or Lean warrant is retained.

The [proof](_proof.md) separates identities of affine prefix maps from
relations that encode the fixed ordinary source. Its minors compute the
saturated integer relation lattice; a rational nullspace alone is insufficient.
The content formula includes every prime and the complete original prefixes.

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/relation_cosets/evidence/_index|Exact finite evidence]]
reconstructs the stated fixtures from their seeds and cuts, including the
signed and quinary controls.

## Roadmap

The algebraic statement is closed at author standing.
[[theory/g2_divergence/L4309_cofinal_comb_precision/_index|L4309 supplies cofinal occurrence of genuine singleton cosets]]
on any hypothetical nonrepeating integer H2 history.
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/relation_cosets/_index|The remaining selection problem]]
asks for useful full height, which this formula does not bound.
