---
name: research/spine_potential/late_source_green/finite_horizon
desc: "A finite original-source defect budget would force integer half-descents; its first two windows are paid and later arithmetic remains open."
tags: []
sources: []
created: 2026-10-29T01:24:48Z
updated: 2026-10-29T01:33:51Z
---

# research/spine_potential/late_source_green/finite_horizon

[[research/spine_potential/late_source_green/_index|..]]

[[research/spine_potential/late_source_green/finite_horizon/evidence/_index|evidence/]]: Exact first-exit and flat-fraction witnesses, finite-boundary and carry checks, and explicitly bounded native diagnostics.

[[research/spine_potential/late_source_green/finite_horizon/failures|failures]]: First-exit and flat-fraction counterexamples preserve the exact killed multiplier repair and its unresolved source price.

***

The target is [[theory/spine_potential/L529_no_divergent_orbit/_index|L529, eventual periodicity of every positive integer orbit]].
It remains open. All proved deductions and refutations here have author
tier 0 standing. The uniform source estimate is open.

Use T(x)=x/2 for even x and (3x+1)/2 for odd x. Put
ell(x)=max(1,floor(log_2 x)), R(x)=T^ell(x)(x), and let tau_g(z)
be the actual successive sample times. For each positive original z set

```text
x_g=R^g(z), gamma(z)=min{g>=1:x_g<=z/2}, infinity allowed,
lambda_t(z)=3^o_t(z)/2^t,
w(z)=2^((7/5)v_3(z+1))/(z+1)^(7/4),
B_H=[2^H,2^(H+1)), W_H=sum_(z in B_H)w(z),
r=49/80, theta_g=((g+64)/64)^2,
V_(H,g)=sum_(z in B_H)w(z)1_(g<gamma(z))lambda_tau_g(z)^r,
N_H=2^ceil(5H/8).
```

The original integer, price, threshold and actual future are unchanged
throughout each head. An infinite head is not discarded.

## Complete conditional argument

1. [[theory/spine_potential/L10854_polynomial_age_head_reduction/_index|The finite polynomial-age identity]] bounds the energy
   E_H(N)=sum_(g<N)theta_g V_(H,g) by W_H, the paid first window,
   and Q_H(N)=sum_(g<N)theta_g[V_(H,g+2)-(4/5)V_(H,g)]_+.
   Both outgoing boundaries are retained with their correct signs.
2. [[theory/spine_potential/L10860_two_window_source_moment/_index|The complete second-window moment bound]] gives
   V_(H,2)<=C W_H2^(55H/64), paying the g=0 positive defect.
   It counts only the complete first parity block and keeps the actual
   source valuation; it does not average the second image as a fresh band.
3. [[theory/spine_potential/L10859_finite_source_horizon_consumer/_index|The endpoint-floor and carry argument]] shows that one source in B_H
   surviving through N_H forces E_H(N_H)/W_H>=c0*2^(7H/8), for large H.
   Each ordinary input u in a window ending at y satisfies
   y+1<=(u+1)^log_2(3). This pays the carry even if an intervening sampled
   state is much larger than the original.
4. **Gap:** [[theory/spine_potential/L10861_finite_source_tail_defect/_index|the finite original-source tail defect estimate]] bounds the sum over
   1<=g<N_H by C W_H2^(beta H), beta<7/8, uniformly for large H.
   Its positive part follows the complete band sum. It remains open.
5. If that gap is closed, the energy upper and lower bounds exclude long
   heads at every sufficiently large integer. Repeated actual half-descents
   then force visits to a finite core and an integer repeat, proving L529.
   Nontrivial cycles are allowed; there is no census of an unknown core.

This uses a finite source-dependent horizon and a wider growth margin
than [[theory/spine_potential/L10855_polynomial_age_defect_budget/_index|the all-age beta<5/16 supplier]].
The conclusions differ: that supplier pays D<infinity, while this one
proves nondivergence directly. No implication to the original fixed-v norm
or D<infinity is supplied. Necessity for L529 and strict weakening of
the target are unknown; no keystone classification is asserted.

## Exact remaining arithmetic input

The first unpaid term g=1 involves THREE sampled windows from the original.
The first-window Holder estimate does not propagate to its conditioned
affine image. The valid worst-future-growth bound has exponent

```text
b_j=[log_2((1+3^(9r alpha^(j-1)))/2)-9r]/9, alpha=log_2(3).
```

Already b_3>r*((3/2)^3-1)-1/9>7/8. This upper bound is insufficient,
not a refutation of the supplier. The next input must control the actual
joint source price, endpoint and later multiplier, preserving signed
compensation. The [[research/spine_potential/late_source_green/finite_horizon/failures|exact killed multiplier majorant]]
is another sufficient finite supplier with the same original labels.

## Evidence and controls

The [[research/spine_potential/late_source_green/finite_horizon/evidence/_index|evidence separates exact witnesses from finite diagnostics]].
On the complete tested bands B_8,...,B_12, Q_H(N_H)=0 in floating
arithmetic and every head exits. This is not a uniform estimate. The
retained 27,31,63728127 heads, 13/20 profile controls, first-exit source
81809, and moving all-odd sources keep their full actual head terms.

Native minus has the expanding multiplier cycle at 10, which defeats
complete Green finiteness. A nondivergence-only consumer may allow that
finite cycle; the finite high-band condition proves no minus Green norm.
Native five loses the original homogeneous quarter moment and tail
contraction. Its analogous geometric ceiling 3/log_2(5)-1 is below 1/2,
while the source-Holder first-window exponent exceeds 361/720>1/2.
The exact native-five 208 cycle separates an infinite orbit-ratio head
from a finite polynomial multiplier tail.

The growing aligned block languages 1101110/1110110, 110/101, and
11110111000/11110110100 remain unexcluded. Their multipliers are
243/128,9/8,2187/2048. A successful supplier would exclude each through
L529; no unexamined bridge is a premise. No recognized external
open-problem implication beyond the stated target and these conditional
exclusions is known here.
