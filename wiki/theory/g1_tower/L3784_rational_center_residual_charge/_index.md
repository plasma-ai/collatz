---
name: theory/g1_tower/L3784_rational_center_residual_charge
desc: |
  Fixed-pair Evertse arithmetic gives a linear primitive residual charge
  after both rational centers and the original integer source are paid.
tags: []
sources: []
id: L3784
statement: |
  Let a=log_2(3). Take any complete selected-anchor prefix of a positive
  integer shortcut-T orbit with positive odd banks M=m_0,m=m_k,
  initial depth d_0, and full reset exponents D=sum_i(d_i+o_i),
  K=sum_i(G_i+d_(i+1)). For reduced rational centers q_0,q_k with
  M+q_0>0 and m+q_k>0 set eta=log_2(H(q_0)H(q_k)),
  H(u/v)=max(|u|,v) for v>0, L=lcm(den(q_0),den(q_k)),
  U=L(M+q_0), V=L(m+q_k), A=3^D U, Z=2^K V, R=Z-A.
  When R is nonzero put g=gcd(A,R), P=A/g, Q=R/g and
  out(z)=|z|/(2^v2(z)3^v3(z)). For every epsilon>0 there is
  C_epsilon independent of the prefix, source and centers such that
  log_2 out(Q)>=(1-a epsilon)K
    -(1+epsilon)(eta+log_2(M+1))-epsilon a d_0-C_epsilon.
  Moreover out(g)=gcd(out(U),out(V)), v2(Z/g)>=K-eta-log_2(M+1),
  and log_2 max(|P|,|Q|)<=a(K+d_0)+eta+log_2(M+1).
  Along prefixes of one fixed source with K tending to infinity and
  eta=o(K), R is eventually nonzero and liminf log_2 out(Q)/K>=1.
  The leading coefficient one on the height charge is sharp on complete
  actual prefixes starting at seed seven. The input is Evertse (1984),
  Theorem 2, display (14), in dimension one.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L3783]
created: 2026-10-27T15:30:00Z
updated: 2026-10-28T08:12:46Z
---

# theory/g1_tower/L3784_rational_center_residual_charge

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3784_rational_center_residual_charge/_proof|_proof]]: Clear two boundary denominators, remove the complete gcd, and apply Evertse to one nondegenerate signed pair.

***

The [proof](_proof.md) specializes the fixed two-summand theorem, checks all
nonvanishing conditions, and retains the full primitive gcd. No estimate
for a growing-dimensional constant or moving-target theorem is used.
The binary content and the outside part of the primitive source share
one charge: 2^v2(g) out(P)<=U. They are not independent height costs.

**Standing.** Author-recorded application of a published theorem, tier 0.
The premise is
[[../library/evertse_1984_sums_of_s_units/_index|Evertse (1984), Theorem 2,
page 228, display (14)]]. The application is derived in the proof;
the source theorem is a literature input. There is no independent review
of this claim. The
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/evidence/_index|shared
evidence command]] checks finite integer identities, exact heights and
valuations on complete words. It cannot test the unspecified theorem
constant or establish the asymptotic conclusion by sampling.
The
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/evidence/_index|joint-charge
evidence]] additionally checks the shared content inequality, complete
seed-seven sharpness controls, and fully primitive signed predictors.

**Dependency role.**
[[theory/g1_tower/L3783_rational_center_boundary_height/_index|L3783 excludes
zero residuals when the two center heights and source are below the clock]],
giving the eventual nonvanishing needed for the fixed-source consequence.

## Roadmap

The lower charge is closed at author standing. It does not refute an
H1-conditional construction that would force a conflicting upper charge:
such a construction would prove L527. The exact missing upper bound and
the tested center constructions are in the
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/rational_centers|charged
rational-center sketch]].
