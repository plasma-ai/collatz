---
name: research/g2_original_source_carry/signed_tails
title: Completed coordinates and the unsupplied signed tail rate
desc: Finite normalized limits separate original-source selection, signed cancellation, and full future gap control; a literal return circuit defeats simple monotone charges.
tags: []
sources: []
created: 2026-10-27T21:20:00Z
updated: 2026-10-27T21:20:00Z
---

# Completed coordinates and the unsupplied signed tail rate

***

All conclusions here are author-recorded. The target remains L528, with
one fixed $J_9$ minimum of the divergent H2 set and one finite bank of
originally cheaper positive integers. A late cheap rational coordinate or
a family of positive finite realizers does not select a member of that bank.

[[theory/g2_divergence/L4676_completed_carry_excess/_index|Reciprocal summability completes the normalized coordinate on every divergent positive original]].
For $x_t=T^t(n)$, $y_t=T^t(m)$, $P_x=3^{O_x}/2^t$ and
$P_y=3^{O_y}/2^t$, it gives finite positive limits
$\Lambda(n)=\lim(x_t+1)/P_x(t)$ and $\Lambda(m)=\lim(y_t+1)/P_y(t)$,
and both multipliers tend to infinity. At $a_t=a_0P_y(t)/P_x(t)$,
the carry $b_t=y_t+1-a_t(x_t+1)$ obeys

$$
b_t=C P_y(t)+a_tH(x_t)-H(y_t),\qquad
C=\Lambda(m)-a_0\Lambda(n),\quad H(x)=\Lambda(x)-(x+1).
$$

Nonzero $C$ determines the infinite sign of $b$. Bounded cofinal returns
require $C=0$. A finite favorable comparison already supplies divergence
of the companion; it supplies neither H2 nor a return envelope.
At slope $43/64$, equality cannot come from a common future because
common-future Lambda ratios belong to $\langle2,3\rangle$.

## The boundary cancellation scale

On a divergent source define

$$
S_x(t)=\sum_{s\ge t,\,x_s\text{ even}}
\log\left(1+\frac1{x_s+1}\right).
$$

In the equality case $C=0$,
$S_y(t)-S_x(t)=\log(a_t(x_t+1)/(y_t+1))$.
At a negative carry $b_t=-c_t$ this equals
$\log(1+c_t/(y_t+1))$. A bounded negative return therefore asks for
a **signed** difference at scale $1/y_t$. The available unsigned estimate
from L6000, with $M_y(t)=\inf_{s\ge t}y_s$ and its constant $K_0$, is

$$
H(y_t)\le(y_t+1)\left(\exp(K_0M_y(t)^{-1/40})-1\right).
$$

Even the stronger hypothetical substitution $M_y(t)=y_t$ gives a scale
of order $y_t^{39/40}$, not a constant. This is a limitation of the
unsigned estimate, not a lower bound on the actual signed difference.
Original source comparison, signed cancellation, and complete return gaps
are three distinct unresolved inputs.

## A nonlinear charge and its exact finite failure

For consecutive negative carries put $W_t=(y_t+1)/c_t$, and use the
actual parities $\epsilon_t,\eta_t$. Direct transport gives

$$
\frac{W_{t+1}}{W_t}=
\frac{1+(1-\eta_t)/(3^{\eta_t}(y_t+1))}
{1+(a_{t+1}(1-\epsilon_t)-(1-\eta_t))/(3^{\eta_t}c_t)}.
$$

On an output-odd step this is at most one, with equality at input-odd
steps and factor $1/(1+a_t/c_t)$ at input-even steps. It pays actual
transients without assigning a terminal cycle. Output-even gains still
need a cumulative bound.

The [[research/g2_original_source_carry/finite_repairs|six-circuit original pair]]
has a return segment from clock 632 to 785 of length 153 and 97 odd
steps in each coordinate. Its defect remains $-36$, and its positive
carry magnitudes are

$$
c_{632}=\frac{11993432800028873357}{44472484532444184},\qquad
c_{785}=\frac{213662222769548547641}{1067339628778660416}<c_{632}.
$$

Here $3^{97}>2^{153}$, both ordinary values increase, every carry in the
segment is negative, the original source is paid, the entire stated
forward floor holds, and the output covering margin is 54. Thus every
potential

$$
\log(x_t+1)+\lambda\Delta_t-\mu\log c_t,
\qquad\lambda\in\mathbb R,\quad\mu\ge0,
$$

increases over this segment. The exact $W$ ratio increases too, as it
does over all selected circuits in both retained fixtures. This refutes
nonincrease based on the displayed finite hypotheses. It leaves open an
amortized charge with additional original-source cost or the full global
minimum hypothesis. The fixtures verify a forward floor only; actual
joining ancestors of a hypothetical divergent H2 minimum would also have
to satisfy its original price floor.

## Controls and consequence

For the odd map $(px+\sigma)/2$, use $z=(p-2)x+\sigma$.
Its even deposit is $\sigma$, and the output-odd/input-even factor is
$1/(1+\sigma a_t/c_t)$. The signed map reverses the monotonicity;
the positive quinary map preserves it but supplies no original-source
selection hypothesis. The native signed cycles at 1,5,17 and quinary
cycles at 1,13,17 pass the exact transport replay. Neither the identity
nor the contact inequality excludes a control by itself.

The remaining useful consumer is
[[theory/g2_divergence/L4677_covering_charge_consumer/_index|the conditional cumulative run-charge lemma]].
Its uniform interval hypothesis must be proved for one original pair.
[[research/g2_original_source_carry/center_accounting|The full primitive cost of changing centers is a concrete next instrument]],
with the unchanged-defect circuit above as a required stress case.
