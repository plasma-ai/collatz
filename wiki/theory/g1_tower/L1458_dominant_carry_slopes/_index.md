---
name: theory/g1_tower/L1458_dominant_carry_slopes
desc: |
  Last-term dominance proves nonvanishing of bounded-coefficient carry forms
  but forces large slopes and vanishing certificate ceilings on diffuse ramps.
tags: []
sources: []
id: L1458
statement: |
  Let d_j>=1 and m_(j+1)(M)=(3^d_j m_j(M)+1)/2^(d_(j+1)+1), m_0=M.
  Put S_j=sum_(a<j)d_a, T_j=sum_(a<j)(d_(a+1)+1),
  a_j=3^(S_j+d_j-1)/2^T_j. Let c_j be a nonzero finitely supported integer
  vector with sum c_j=0, first and last support i<t, H=max |c_j|, and
  d_j>=Theta>=2 on i..t. If H<R-1, R=3^Theta/2^(Theta+1), then
  F(M)=sum c_j 3^(d_j-1)m_j(M)=UM+V is nonzero for every M>0 and
  |U|>=a_t/(3^Theta-2^(Theta+1))>a_i/2^(Theta+1).
  If d_j is nondecreasing, unbounded, and 0<=d_(j+1)-d_j<=h, apply this
  with Theta=d_i. Set K_eff=min_(c_j!=0)(d_(j+1)+1+v2(c_j)),
  D_eff=min_(c_j!=0)(d_j+v3(c_j)), and P_i=3^S_i/2^T_i. Then
  2^K_eff*3^(D_eff-1)/|U| <= 2^h*9^d_i/P_i -> 0 as i->infinity.
  The limit is uniform over the stated coefficient vectors. Divisibility
  from cancellation beyond these individual valuation minima is not covered.
  [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-10-24T23:09:42Z
updated: 2026-10-24T23:09:39Z
---

# theory/g1_tower/L1458_dominant_carry_slopes

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L1458_dominant_carry_slopes/_proof|_proof]]: Geometric domination bounds the slope from below; individual valuation
normalization cannot recover growing bounds on a bounded-increment tape.

***

**Standing.** Author-recorded proof, tier 0. The [proof](_proof.md) keeps
the affine dependence on one initial bank throughout. Its asymptotic claim
is analytic, not inferred from a finite computation. No independent review
or Lean warrant is asserted.

The quantity bounded above is the ceiling for the elementary divisibility
certificate described by
[[theory/g1_tower/L1451_affine_carry_certificates/_index|L1451's nonzero-form
interface]]. The statement itself proves the slope and valuation estimates
directly. It does not exclude relations with larger coefficients or greater
cancellation. Necessary positive-bank and 3-adic tests also cannot reject a
positive integer zero that already satisfies those tests.

[[theory/g1_tower/L1459_primitive_grouped_budget/evidence/_index|Shared exact
evidence]] checks rational boundary cases, bounded-increment tapes and the
effective valuation estimates. The
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_grouping|whole-target
argument]] explains why extra cancellation needs a separate nonvanishing input.

## Roadmap

The stated coefficient regime is closed at author standing. Nonvanishing
outside that regime, with useful simultaneous divisibility, remains open.
