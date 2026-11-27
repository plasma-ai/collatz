---
name: theory/g1_tower/L3314_critical_clock_pair
desc: |
  One exact coefficient cancellation supplies paid positive forms for a
  literal formal H1 source whose real radius is exactly two thirds.
tags: []
sources: []
id: L3314
statement: |
  Put alpha=log_2(3/2), p_j=j(j+13)/2, G_j=floor(alpha p_j)-2j,
  g_j=G_(j+1)-G_j and c_j=(2^g_j-1)2^G_j for j>=0.
  Let Phi(Z)=sum_j c_j Z^p_j and f(Z)=Z^6 Phi(Z).
  Then g_j>=1, the coefficients are literal cumulative reset powers,
  and the reset schedule d_j=j+6, g_j satisfies formal H1.
  The real radius of f is exactly 2/3 and f_R(2/3)<=3/5.
  Nevertheless f_2(2/3) is not a negative ordinary integer.
  More precisely, for j>=5 set s=j+6, D=p_(j-1)+1,
  N=p_j+s, B=(2^g_(j-1)-1)-2^g_(j-1)(2^g_j-1)Z^s,
  and A=[B Phi]_(<=D). Then ord_Z(B Phi-A)=N,
  both B(2/3) and A(2/3) are positive, and the complete original
  image u=3^(D+6)B(2/3), v=2^6 3^D A(2/3) is integral.
  Under f_2(2/3)=-Y it satisfies 2^V divides uY+v, where
  V=6+min(N+G_j+g_(j-1),p_(j+1)+G_(j+1)).
  Its full coefficient price C obeys
  V-log_2(C)>alpha j+6-alpha>j/2+5.
  More generally, for any fixed alpha<beta<alpha+2 and positive
  integer a such that alpha(a+1)>beta+1, replace p_j by
  j(j+2a+1)/2, G_j by floor(alpha p_j-beta j), and f by Z^a Phi.
  The same construction along cofinally many decreasing weighted
  terms excludes a negative ordinary integer value of f_2(2/3).
  These are cofinal paid positive first forms, not a second-minimum
  bound or a theorem for arbitrary H1 sources.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T23:58:49Z
updated: 2026-10-28T00:14:53Z
---

# theory/g1_tower/L3314_critical_clock_pair

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3314_critical_clock_pair/_proof|_proof]]: Literal clock bounds, a two-term denominator and a positive finite-sum
identity give a cofinal linear saving at the same original bank.

[[theory/g1_tower/L3314_critical_clock_pair/evidence/_index|evidence/]]: Exact cancellation, full prices, valuation bounds and preserved cyclic roots for the critical clock.

***

**Standing.** Author-recorded, tier 0, with no independent review or
Lean verification. The [proof](_proof.md) gives the entire infinite
argument. The [evidence](evidence/_index.md) reconstructs the stated
rows and exact sign controls; finite tests do not supply the cofinal
conclusion.

The [full-source sketch](../../../research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/full_fibers/_index.md)
needs a paid nonroot first form or a second-minimum bound. Here a
two-term denominator cancels one future coefficient. Its actual
dyadic order includes the literal even clock, beyond formal contact.
The root test follows from a decreasing sequence of real weighted
terms and an exact finite-sum identity for A. Every coefficient of
B and Z^6 A is priced at the original bank.

This source lies outside
[[theory/g1_tower/L3313_exceptional_contact_exclusion/_index|the radius-at-least-one exceptional-contact theorem]].
Its contacts satisfy N/D tending to one, so a contact-2D supplier
is unnecessary for this particular family. Simple truncation has a
negative saving of linear order in j; the cancellation repairs that
failure. The literal reset rule bounds the odd coefficient parts,
which a prescribed-bank construction such as
[[theory/g1_tower/L3311_boundary_prescribed_bank/_index|the nonliteral fixed-bank control]]
does not provide.

The formal H1 schedule is not asserted to be the orbit of an
ordinary positive integer: the theorem excludes that realization.
Its normalized real reset multipliers grow, so the proof is not a
consequence of real contraction or a failed depth lower bound.

**Controls and integrality.** The positive-coordinate conclusion
uses the plus-bank form uY+v. Under the minus control the form is
uY-v, and its positive root remains. The plus-five cyclic source
does not satisfy the decreasing-real-term hypothesis at 2/5.
The actual seed-seven source retains its original root Y=8.
The final contradiction uses one fixed ordinary integer Y, not
separate finite integer realizers of the word.

## Roadmap

The specified source and the stated fixed-parameter family are
excluded at author standing. The general constructor at the end
of the proof gives a sufficient clock and gap inequality. It has
no established cofinal application to
arbitrary H1, and its raw-price criterion fails on the unit-gap Thue calibration.
L527, L3002 and L1467 remain open.
