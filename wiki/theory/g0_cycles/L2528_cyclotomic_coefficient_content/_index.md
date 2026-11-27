---
name: theory/g0_cycles/L2528_cyclotomic_coefficient_content
desc: >-
  L2528: Cyclotomic factors give the exact capped prime-power content
  of every actual-state resultant pencil.
tags: []
sources: []
id: L2528
statement: >-
  With K>=2, D=2^E-3^K>0, balanced matrix M, nonzero nonnegative
  integral forcing f and actual stable states h_j from L2494,
  put g=gcd(D,P_f(3)), Psi_d(X)=3^phi(d)Phi_d(X/3), and
  G=P_h0+sum_(j=1)^(r-1) Z_j P_hj for r>=1. For every prime
  power p^k exactly dividing D, the valuation of gcd(D,Pcal_r)
  is min(k,sum_(d dividing K+1) v_p(content_Z Res_X(Psi_d,G))),
  with v_p(0)=infinity. The d=1 content has D-part exactly g.
  The same splitting applies to the anchored single-state members,
  with divisors of their anchor degree and with powers of three
  ignored for the lower anchor. Consequently the D-part of any
  intersection of these members and pencils has valuation
  min(k,v_p(g)+a_p), where a_p is the minimum of their d>1
  valuation sums.
status: proved
tier: 0
depends_on: [L2494, L2507, L2522]
created: 2026-10-27T22:30:54Z
updated: 2026-10-27T22:30:54Z
---

# theory/g0_cycles/L2528_cyclotomic_coefficient_content

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2528_cyclotomic_coefficient_content/_proof|_proof]]: Coefficientwise resultant congruence, multiplicative content valuations, and integral closed odometers prove L2528.

***

The [proof](_proof.md) identifies the complete coefficientwise argument.
This is an identity with capped valuations. It does not supply a strict
divisor bound or prohibit one from the actual forcing and carry data.
The d>1 factors may meet the true root in ramified residue characteristic.

**Dependency roles.**
[[theory/g0_cycles/L2494_balanced_closure_stabilization/_index|L2494]]
gives the actual integral odometers.
[[theory/g0_cycles/L2507_opposite_anchor_consumer/_index|L2507]]
defines the anchored members, and
[[theory/g0_cycles/L2522_coupled_pencil_consumer/_index|L2522]]
defines their coupled coefficient contents.

**Standing.** Author-recorded, tier 0. No independent examination or
whole-target solution is claimed.

## How to verify

Read the proof and run the
[[research/g0_cycles/shared_integer_values/coupled_pencils/evidence/_index|shared evidence entry point]].
The finite interpolation checks are additional tests of the formulas;
uniformity follows from the polynomial congruence and content argument.

## Roadmap

No gap is asserted in the stated identity. The uniform strict supplier
[[theory/g0_cycles/L2526_strict_coupled_pencil_supplier/_index|L2526]]
and the whole cycle target remain open.
