---
name: theory/g1_tower/L3315_six_term_critical_clock
desc: |
  A six-term denominator and cofinal nonpositive clock increments give
  positive paid forms beyond the one-cancellation clock range.
tags: []
sources: []
id: L3315
statement: |
  Put alpha=log_2(3/2), p_j=j(j+13)/2, G_j=floor(alpha p_j)-3j,
  g_j=G_(j+1)-G_j, c_j=(2^g_j-1)2^G_j, Phi=sum_j c_j Z^p_j,
  and f=Z^6 Phi. All g_j are positive. The set
  J={j>=12:g_j<=g_(j-1)} is infinite, and f_2(2/3) is not a
  negative ordinary integer. Explicitly, for j in J put s=j+6,
  D=p_j-s+4, N=p_j+2s, and (a,b,c,d)=(c_(j-2),c_(j-1),c_j,c_(j+1)).
  Let q=min(2G_(j-1),G_(j-2)+G_j),
  B=2^(-q)(b^2-ac Z-bc Z^s+ad Z^(s+2)+c^2 Z^(2s)-bd Z^(2s+1)),
  and A=[B Phi]_(<=D). The pair is integral, has exact contact N,
  and both A(2/3) and B(2/3) are positive. Its full original-bank
  coefficient price C and guaranteed dyadic value order V satisfy
  V-log_2(C)>alpha j+3-4alpha>j/2. The source is literal formal H1,
  has real radius exactly 2/3, and its real series converges there.
  This excludes the specified clock, not arbitrary H1 sources.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T00:06:00Z
updated: 2026-10-28T00:14:53Z
---

# theory/g1_tower/L3315_six_term_critical_clock

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3315_six_term_critical_clock/_proof|_proof]]: Six exact cancellations, a cofinal discrete-clock choice and complete
two-place price accounting exclude the specified boundary source.

***

**Standing.** Author-recorded, tier 0; no independent review or
Lean verification. The [proof](_proof.md) establishes the infinite
selection, positivity, complete price and dyadic bounds directly.
It uses no finite-data extrapolation or external theorem.

[[theory/g1_tower/L3314_critical_clock_pair/_index|The one-cancellation construction]]
has raw saving (2+alpha-beta)j+O(1) on clocks with
G_j=floor(alpha p_j-beta j). At beta=3 that saving tends to
minus infinity. This denominator cancels an additional block,
and the raw saving becomes alpha j+O(1). Dividing a common
power of two from the polynomial coefficients preserves integral
formal contact; the dyadic tail order is then recomputed from
those actual divided coefficients.

The [whole-target sketch](../../../research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/full_fibers/_index.md)
can use this explicit positive first form instead of a short
independent pair on the specified source. It does not infer a
similar cancellation or a paid cofinal cut from H1 alone.

**Controls and integrality.** Both coordinates are positive in
the plus-bank form uY+v. The minus-sign form has a different
root test: uY-v can vanish at a positive bank. The cyclic
seed-seven and plus-five sources do not have the stipulated
quadratic support and clock, and their rational roots are not
discarded. Their exact original-bank root identities are retained
in [L3314's controls](../L3314_critical_clock_pair/evidence/_index.md).
The cofinal selection uses log_2(3/2)<1. Replacing three by five
makes log_2(5/2)>1, so the integer-increment argument no longer
forces the selected indices to be infinite.
The size contradiction uses the same fixed ordinary integer Y
at all selected indices. No infinite positive integer realizer
is inferred from finite prefixes.

**How to verify.** Check the six canceled coefficients, the
integer normalization, the positive quadratic expression, and
the six first remaining tail terms in the proof. The theorem
is noncomputational. The cutoff j>=12 is used to obtain explicit
uniform ratio and tail bounds.

## Roadmap

The specified clock is excluded at author standing. Higher
cancellation constructions and a transfer to arbitrary H1
remain unproved. The unit-gap Thue price problem is unchanged;
L527, L3002 and L1467 remain open.
