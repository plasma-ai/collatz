---
name: theory/g0_cycles/L9076_unit_carry_repetition_rigidity/_proof
desc: "At unit forcing, level-one and level-two carries cannot first close only after several repetitions of a source word."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/g0_cycles/L9076_unit_carry_repetition_rigidity/_proof

***

The height decoder in
[[theory/g0_cycles/L9073_variable_height_divisor_transport/_index|L9073 makes each legal row deterministic]].
At level $L$ its numerator is

\[
B_L(C)=3C+2^L-2^{h(C)}.
\]

For $L=1$, the additive digit belongs to $\{0,1\}$, so for
integer $C'>C$ the difference satisfies
$B_1(C')-B_1(C)\ge3(C'-C)-1>0$. At $L=2$, the digit belongs
to $\{0,2,3\}$, and

\[
B_2(C')-B_2(C)\ge3(C'-C)-3\ge0.
\]

Exact division by the prescribed $2^e$ preserves the respective
order property. Restricting to integer outputs with a legal decoder,
positive target exponent and any required bounds also preserves it.
Composition through one full word is therefore a nondecreasing partial
map on an ordered subset of the integers.

A nondecreasing partial map has no nonconstant periodic orbit. If
$T(c)>c$, applying monotonicity successively gives
$T^2(c)\ge T(c)>c$, and all further iterates stay above $c$.
If $T(c)<c$, the analogous decreasing inequality prevents a return.
All iterates in a putative periodic orbit belong to the partial domain,
so no total-map assumption is needed. Thus $T^s(c)=c$ implies
$T(c)=c$. The decoder and deterministic row map then force the
heights and target exponents to repeat after one word.

The estimate uses actual unit forcing. At nonunit forcing the digit
spread is multiplied by $\delta$; for instance at $\delta=7,L=1,e=2$
the carries $3,4$ map to $4,3$. That example is a nonminimal
forcing-seven copy of the unit-cycle boundary, not a nontrivial
minimal-denominator source.

At level three with unit forcing, $h(15)=0$ and $h(16)=3$, and

\[
(3\cdot15+8-1)/4=13,
\qquad (3\cdot16+8-8)/4=12.
\]

The decoded output heights are zero and two, giving target exponents
two and one. Thus the simple local monotonicity proof does not extend.
This is only a local failure; it supplies neither a repeated ordinary
source with a longer carry period nor a general failure of repetition
rigidity at higher levels. The evidence also retains the native signed
and multiplier-five controls without changing their forcing.
