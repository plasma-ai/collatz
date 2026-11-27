---
name: theory/g2_divergence/L4929_same_original_reanchoring_factor/_proof
title: "Proof of L4929"
desc: "Resetting the reference to the paid integer 1 can bound the current relative carry, but every reset contributes a necessary factor to the original completion."
tags: []
sources: []
created: 2026-10-28T21:00:00Z
updated: 2026-10-28T21:00:00Z
---

# Proof of L4929

***

## The representation and its factor

For one unchanged positive ordinary pair, let $X,Y$ be actual
$z=x+1$ coordinates at their chosen clocks. Keep both accumulated
homogeneous gains $P,Q$ from the original cuts. Ordinary exact transport
multiplies the affine slope by the source gain divided by the input gain,
as in
[[theory/g2_divergence/L4923_primitive_relative_carry_criterion/_index|L4923]].

At a cut with $Y\ge3$ choose $-4\le q<0$ and put

$$
a_{\rm new}=\frac{Y-2}{X-q}>0,\qquad
b_{\rm new}=2-a_{\rm new}q.
$$

Then $a_{\rm new}X+b_{\rm new}=Y$ and
$a_{\rm new}q+b_{\rm new}=2$. Neither original integer nor either clock
has changed. If $a_{\rm old}$ is the slope just before the reset, define
$\theta=a_{\rm new}/a_{\rm old}$ and multiply the retained factor $R$
by $\theta$. Induction over ordinary transport and resets gives

$$
a_{\rm current}=a_0\frac QP R. \tag{1}
$$

At every actual cut, not only reset cuts, it follows that

$$
\frac YQ=a_0\frac XP R(1+\rho_{\rm current}),
\qquad
\rho_{\rm current}=\frac{b_{\rm current}}{a_{\rm current}X}. \tag{2}
$$

If $\rho_{\rm fixed}$ denotes the unreset representation transported
from $a_0$, then $1+\rho_{\rm current}=(1+\rho_{\rm fixed})/R$.
Suppressing $R$ discards precisely the completion factor being estimated.

## A bounded current carry and the remaining envelope

At a reset,

$$
1+\rho_{\rm current}
 =\frac{Y}{Y-2}\frac{X-q}{X}.
$$

For $X\ge2$, $Y\ge3$ and $-4\le q<0$, both factors are at least one
and at most three. Thus

$$
1\le1+\rho_{\rm current}\le9. \tag{3}
$$

If $0<c\le X/P\le C$, equations (2) and (3) show

$$
a_0cR\le Y/Q\le9a_0CR
$$

at reset cuts. This proves the stated equivalence of cofinal boundedness.
Source completion is nondecreasing, so cofinal boundedness suffices for
a bound at all clocks. Under divergent input,
[[theory/g2_divergence/L4931_original_completion_divergence_equivalence/_index|L4931]]
supplies the two-sided input completion bound and identifies bounded
source completion with divergence of that same source. No new
divergence theorem follows merely by changing coordinates.

The native source value 1 has $Y=2$, where this reset would have zero
slope. Retain the old representation at such a cut and wait for a source
value at least two. Valid source cuts are cofinal on every positive
orbit because $1$ maps to $2$. A coupled choice of input cuts remains
part of any proposed supplier; it is not supplied by this observation.
On an eventually cyclic source under divergent input, completion tends
to infinity and (3) forces $R$ to tend to infinity along valid reset cuts.

## Guards, exact tests, and controls

A new representation can insert arbitrary denominator primes into its
slope numerator and thereby evade
[[theory/g2_divergence/L4928_finite_representation_prime_anchor_obstruction/_index|the fixed-representation obstruction]].
It can also introduce new powers of two in the denominator.
One must use actual source parities until any new binary and ternary
guards are proved; an odd-denominator parity rule cannot be reused
without checking its hypotheses.

The retained exact test re-anchors one positive original pair at four
cuts, using $q=-2^{1008}/(3^{1008}-2^{1009})$, and checks 120 paired
actual steps. Every new representation has reference 2, its slope
numerator contains the indicated denominator factor, and (1)--(3) hold
with the full factor product, which is not one. This is an identity test,
not a uniform estimate.

Equations (1)--(3) are bookkeeping valid well beyond the ternary case;
they cannot exclude a native signed or quinary cycle. The original
ternary J9 price of anchor 1 in the guarded application comes from
[[theory/g2_divergence/L4926_original_price_first_integer_anchor/_index|the first-anchor theorem]].
The missing target input is a bound for $R$ from the complete minimum
premise, with cofinal full source depth still separate.
