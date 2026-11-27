---
name: theory/models_computation/pair_trace/L6026_unit_denominator_price/_proof
desc: "The first integral state needs one further odd step exactly when it is a nonunit; this yields the sharp unit price."
tags: []
sources: []
created: 2026-10-27T02:50:00Z
updated: 2026-10-27T02:50:00Z
---

# theory/models_computation/pair_trace/L6026_unit_denominator_price/_proof

***

Write a chronological word as

\[
 F_v(y)=\frac{3^P y+C_v}{2^M},\qquad
 q=\frac{2^M x-C_v}{3^P}=\frac{u}{3^e},\qquad
 \gamma=\frac{3^P}{2^M A}.
\]

L6023 shows that the first integral state occurs just after the e-th
odd letter, at position h, with h=0 for e=0. Every integer state in
the remaining tail is positive: nonpositive integers are forward
invariant under the shortcut plus map and cannot reach x>0.

Let z be this first integer and let delta indicate 3|z. If delta=0,
the state is already a unit. If delta=1, even steps preserve
divisibility by three, and the next odd step produces a unit. That
odd step must occur because x is a unit. Units are forward invariant.
Thus the first unit cut k has exactly d=e+delta odd letters before
it, and the legal unit cuts are exactly all positions j>=k.

Removing that prefix gives relative clock

\[
 \gamma\frac{2^k}{3^d}
 =E_U(v)2^{k-d},\qquad E_U(v)=\gamma(2/3)^d.
\]

The suffix has no greater length and retains its full endpoint guard.
This proves that each provisional score is dominated by an actual
unit head at the same length cap. Conversely an actual unit head
has e=delta=0. Taking suprema proves equality at each cap and without
a cap. Attainment is not needed for this equality.

Suppose d>0 and prepend a word a of length r and count Q. When e>0,
the source numerator is \(2^r u-3^e C_a\), a unit modulo three;
the new denominator exponent is e+Q. Clearing reaches the same z,
so delta is unchanged. When e=0 and delta=1, Q>0 gives numerator
\(2^r z-C_a\), again a unit modulo three because C_a is a unit.
The denominator exponent is Q. After its Q-th odd letter the state
is a power-of-two multiple of z, still divisible by three, and one
additional odd letter is required. Q=0 is immediate. Therefore

\[
 d_U(av)=d_U(v)+Q,\qquad
 E_U(av)=E_U(v)\frac{3^Q}{2^r}(2/3)^Q
        =E_U(v)2^{Q-r}.
\]

For sharpness take x=5, A=1 and v=1. The source is the positive
nonunit 3, gamma=3/2, and the only unit suffix is the empty head.
Any actual head into 5 with clock above one has positive source
below 5. Its possible unit sources 1,2,4 stay in {1,2,4} and never
reach 5. A return from source 5 cannot gain: a positive plus-map
cycle has \(x=bx+c\), c>0, hence b<1. Thus kappa_U(5)=1,
and any extra unit discount larger than 2/3 would give a false gain.

The algebra is not a convergence criterion. On 3x-1 the unit cycle
5--110-->5 gives unbounded legal clocks (9/8)^r. On 5x+1, clearing
the provisional source 13/5 at endpoint 7 gives score one, not a
gain. The evidence checks these controls separately.
