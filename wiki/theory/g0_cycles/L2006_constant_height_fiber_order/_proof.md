---
name: theory/g0_cycles/L2006_constant_height_fiber_order/_proof
desc: "Literal inverse phases, primitive periods, an ordinary-integer rank, and a multiplicative-order obstruction."
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T00:00:00Z
---

# theory/g0_cycles/L2006_constant_height_fiber_order/_proof

***

Use the notation of
[[theory/g0_cycles/L2005_constant_height_normalized_return_ring/_index|L2005's source equations]].
The odd-reversal half-return gives $2^a u_i-3^t v_i\in\mathbb Z$ and its
companion. At any denominator prime both coefficients are units, so the
negative valuations of $u_i$ and $v_i$ agree. The step equations preserve
these denominators. Their common reduced denominator $\delta$ is prime to
six. The inverse source equations $l_i=Bu_i+v_i$ and
$\sigma_i=u_i/B+v_i$ give

$$v_i\equiv-Bu_i\pmod{\mathbb Z},\qquad B^2\equiv1\pmod\delta.$$

The half-return congruence then shows
$\delta\mid2^a+B3^t$, hence $\delta\mid G$. The original odd source
values give $\nu_2(u_i)\ge H+1$; $v_i$ is a 2-adic unit.

For $0\le h\le H$, write $b=2^h$. Direct substitution in L2005's swap
equations proves the literal source equations for

$$l_i^{(h)}=b u_i+v_i,\qquad \sigma_i^{(h)}=u_i/b+v_i.              \tag{1}$$

Keep normal exponent $\alpha_i$ and use $\alpha_i\pm h$ at each reversal
in the original orientation. All exponents stay positive. The same
periodic swap loop supplies every phase and the full return.

If $l_i^{(h)}$ is integral, subtracting $l_i$ shows
$\delta\mid b-B$, since the reduced numerator of $u_i$ is a unit modulo
$\delta$. Conversely $b=B\pmod\delta$ gives integrality of both expressions
in (1), because also $b^{-1}=B\pmod\delta$. There is no extra power of
two in a denominator, since $\nu_2(u_i)>h$. Both values are positive and
odd. This proves the criterion at every phase of one ordinary orbit.

For $h>0$, the exponent word determines its normalized letters by
$\alpha_i=(e_i^{(h)}+e_{i+t}^{(h)})/2$ and its signs by the half-window
sum $h_i^{(h)}/h$. The original exponents are recovered as

$$e_i^{(H)}=\alpha_i+(H/h)(e_i^{(h)}-\alpha_i).$$

Any period of one word is a period of its half-window sums and of this
reconstruction, and conversely. The primitive word periods therefore
agree. For a positive forcing-one source, the unique affine fixed point
of a word and the exact valuations identify word period with orbit period.
For $h=0$, the two values coincide at $z_i=u_i+v_i$, with period at most
$t$. This fold is nontrivial: $z_i$ is a positive weighted average of the
two original positive odd integers, so $z_i=1$ would force both to be 1
and hence the original cycle to be trivial. For $h>0$, nonzero half-height
itself rules out the trivial cycle.

If $h<H$, positivity of $u_i$ gives both
$bu_i+v_i<Bu_i+v_i$ and $u_i/b+v_i<Bu_i+v_i$. Thus the maximum over the
whole new orbit is strictly below the original maximum. The fixed rank

$$\bigl(\text{primitive odd period},\ \text{maximum ordinary orbit value}\bigr)$$

strictly decreases: at positive height the first coordinate stays fixed,
and at height zero it decreases. This rank is well founded on ordinary
integer cycles; it would not supply a well-founded maximum coordinate for
arbitrary positive rational sources.

Put $\delta_D=\gcd(\delta,B+1)$ and $\delta_M=\gcd(\delta,B-1)$.
The coprimality of $B-1,B+1$ and $\delta\mid B^2-1$ give
$\delta=\delta_D\delta_M$. Reducing the numerators of $u+v$ and $u-v$
using $v=-Bu\pmod{\mathbb Z}$ proves that their denominators are exactly
$\delta_D$ and $\delta_M$. If $\delta_D=1$, the height-zero fold is an
integer nontrivial cycle of smaller period, contradicting globally least
nontrivial period. If $\delta_M=1$, every $w_i=u_i-v_i$ is an ordinary
odd integer. The normal recurrence $(3w-1)/2^\alpha$ preserves its nonzero
sign, and a reversal flips it. Odd reversal parity cannot close. Thus
$\delta_M>1$; since it is prime to six, $\delta_M\ge5$.

Let $s=\operatorname{ord}_\delta(2)$, with $s=1$ for $\delta=1$.
Allowed heights satisfy $h=H\pmod s$, so a lower nonnegative height exists
exactly when $H\ge s$. When $\delta_D>1$, one has $s\mid2H$ and
$s\nmid H$. Equivalently $s=2h_0$, where $h_0\mid H$ and $H/h_0$ is
odd. The smallest allowed nonnegative height is $h_0$; there is a descent
exactly when this odd quotient exceeds one.

If $H$ is an odd prime and $\delta_D>1$, the order of 2 modulo
$\delta_D$ divides $2H$ but not $H$, since $2^H=-1\pmod{\delta_D}$.
The only alternative to $2H$ is order 2, which would force
$\delta_D\mid3$, impossible. The full order modulo $\delta$ also equals
$2H$. This is a rigorous obstruction to lower height in the fixed loop.

More generally retain just the identical sum loop $z$, with denominator
$\delta_D$. Any integer lift at height $h$ has
$z_i=(l_i+2^h\sigma_i)/(2^h+1)$, hence $\delta_D\mid2^h+1$.
At odd prime height the order calculation forces $h=H\pmod{2H}$.
Changing the twist while preserving this exact sum loop cannot evade the
obstruction.

## What representative selection permits

A smaller positive-height target alone does not contradict globally least
period. If the class of nontrivial constant-height cycles of globally least
period is nonempty, one may additionally choose a representative with
minimum maximum value within that class. Positive-height lifts retain the
period and the constant-height class. They also retain the residual gcd
guards: $\delta_D\mid D,2^h+1$ and $\delta_M\mid M,2^h-1$.
For the range $H\ge21$, the exclusion at $1\le h\le20$ supplied by
L1082 can be used as a separate premise when restricting the class to
that range. No claim here silently uses a census above 20.

For such a minimum-maximum representative, descent is unavailable, so
$s>H$. Since $s\mid2H$, this means $s=2H$. This reduces the existence
question to a full-order denominator; it does not exclude it.

## Exact controls

At forcing 59, $H=2$ and $\delta=5$, the only allowed height is 2 because
$\operatorname{ord}_5(2)=4$. At forcing 52283, the word
$\alpha=(1,1,7)$ with its last letter reversed has $H=6,\delta=5$ and
allows heights 2 and 6; its initial pair is $(124621,133)$.
The same literal height formulas and rank comparison hold at a fixed
positive forcing. The forcing-one nontriviality and least-period consumer
are used only where stated.

The evidence checks the criterion, all phases, primitive periods and
maximum inequalities on 600 explicitly denominator-cleared sources. For
the rational parameter control at height 37, it checks
$\operatorname{ord}_{g_D}(2)=\operatorname{ord}_G(2)=74$ without asserting
that the tuple specifies an actual source denominator. These checks do not
turn the unavailable lower-height operation into a forcing-one exclusion.
