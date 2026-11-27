---
name: theory/g0_cycles/shifted_gcd/L11911_repeated_reference_cost/_proof
title: "Proof: Integer cost of repeated reference completions"
desc: "A complete reference can approach an ordinary source in real value while its integer coordinate grows."
tags: []
sources: []
created: 2026-10-29T10:33:42Z
updated: 2026-10-29T10:33:42Z
---

# Proof: Integer cost of repeated reference completions

***

Use the [claim page's conventions](_index.md). Let w have multiplier
R=P/Q in (0,1), integer fixed phase z, and offset C. Let V have data
P_V,Q_V,S_V and put

\[
\Delta_V=(P_V-Q_V)z+CS_V\ne0.
\]

For l>=2 and t>=1 take the complete reference \(w^l V w^t\), and set

\[
D_{l,t}=Q^{l+t}Q_V-P^{l+t}P_V.
\]

Assume this divisor is positive. Its fixed phase zeta obeys

\[
\zeta-z=\frac{P^tQ^l\Delta_V}{D_{l,t}}.         \tag{1}
\]

Indeed, the initial copies of w fix z. Applying V displaces z by
Delta_V/Q_V, and the final copies multiply that displacement by R^t.
Divide by one minus the full return multiplier to obtain (1).

The raw divisor is prime to six. Since z is integer, its addition does
not change the reduced denominator of the right side. Thus

\[
G=\gcd(D_{l,t},\Delta_V),\qquad q_\zeta=D_{l,t}/G,
\]

and

\[
q_\zeta|\zeta-z|=P^tQ^l\frac{|\Delta_V|}{G}
                    \ge P^tQ^l.                \tag{2}
\]

The same integer source makes Delta_V an integer. A rational closed source
cannot silently replace it in (2).

Both neighboring radius-(|w|-1) contexts of w are protected: two initial
copies supply the current future and its appended next input, and the final
copy supplies the required past. One initial copy alone may lose the
appended input if V starts with a different letter. The coordinate at
either protected source is an integer by the full-context argument in
[[theory/g0_cycles/shifted_gcd/L11910_reference_interchange_arithmetic/_index|L11910]].

## A single-interchange completion

Suppose V is obtained from w by one AB/BA interchange. Then P_V=P,
Q_V=Q, and the ordinary fixed-point equation yields

\[
\Delta_V=C(S_V-S_w).
\]

By [[theory/g0_cycles/shifted_gcd/L11910_reference_interchange_arithmetic/_index|L11910's single-interchange formula]],
this is C times a signed product of powers of two and three. Consequently
G=gcd(D_(l,t),C). If C<min(P,Q), increasing t by one multiplies the
nonzero magnitude of the integer coordinate at a fixed protected modulus
by P*G_old/G_new>=P/C>1. Increasing l gives the factor at least Q/C>1.

For this same-product completion D_(l,t)=Q^(l+t+1)-P^(l+t+1), whereas
the ratio of successive real errors as t increases is

\[
R\frac{1-R^{l+t+1}}{1-R^{l+t+2}}<1.             \tag{3}
\]

Thus the real approximation improves while both integer coordinates
worsen. The actual C=K/5 is less than a and b, so the small-offset
hypothesis holds for every nonempty w in that application. This result
concerns this completion family, not every compatible periodic reference.

The [[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/same_radius_switching/reference_selection|reference-selection analysis states the remaining cancellation and q=1 gaps]].
