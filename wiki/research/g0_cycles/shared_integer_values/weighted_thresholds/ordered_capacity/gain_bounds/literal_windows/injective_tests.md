---
name: research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/literal_windows/injective_tests
desc: Anchored-block capacity, an exact one-excursion obstruction and the limit of relative-slack transport.
tags: []
sources: []
created: 2026-10-29T15:25:00Z
updated: 2026-10-29T15:25:00Z
---

# research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/literal_windows/injective_tests

***

The ordinary target is
[[theory/g0_cycles/L10326_least_cycle_flat_record/_index|flatness of the least nontrivial integer cycle]], together with F,
exclusion of ordinary cycles having flat records. Both are open. The
stronger rational injective supplier is only a diagnostic. These tests
identify what the ordinary source-capacity argument actually retains.

## A capacity cut covering every anchored schedule

[[theory/g0_cycles/L10327_anchored_block_source_capacity/_index|The anchored-block theorem]] rejects every concatenation of the two
retained blocks with adaptive depth between 38 and 565, independently
of the repetition count and scheduling. If the source sets are occupied,
the global minimum is a block boundary below $H$. Its next two boundaries
are below $4H$. Every outgoing modulus is at least $4H$, so all three
sets are singletons. Their windows have only two possible words, forcing
a collision. This uses the connected actual values and distinct integer
occupants, rather than an additive local potential.

Thus changing the number, order or height variation of these same blocks
cannot repair the assignment in this depth band. The argument does not
classify blocks with different protected integer paths or arbitrary depths.
The theorem's proof also explains why the integer offset clearing is
outside its height band: for the particular rational witness its reduced
denominator $q$ obeys $qH>2^{564}$, hence $q>2^{527}$.

## A single excursion cannot replace the repeated dips

Fix the same $P,Q,n$ and depth 38, but allow every word
$P1^A dQ$, with $A\ge0,d\ge1$. Write

$$
T_P(x)=u(x+s_P),\quad T_Q(x)=vx+\beta_Q,\quad
s_A=s_P+u^{-1}-\frac{2}{3(3/2)^A u}.
$$

The full map is $f(x)=a(x+s_A)+\beta_Q$ with $a=3^K/2^E$.
The positive shift satisfies $0<s_A<s_\infty:=s_P+u^{-1}$. Its fixed
source, when $a<1$, satisfies

$$
x+s_A=\frac{s_A+\beta_Q}{1-a},\qquad
H=\frac{K(x+s_A)}{3(s_A+\beta_Q)}.
$$

Passing the first window requires $x\ge n$. Put $C=s_\infty+\beta_Q$.
Depth 38 therefore forces

$$
K<\frac{3C\,2^{37}}n,\qquad 182\le K\le545.
$$

For each of these 364 lengths, choose the least positive drop giving
$2^E>3^K$. Larger drops decrease the fixed source, so this covers all
$d$. Exact evaluation gives a maximum strictly between 1825 and 1826,
attained at $K=306,A=124,d=47$. It is far below $n=1410123943$.
This is a complete obstruction for this fixed-prefix family at depth 38,
not for every one-excursion construction.

## Relative slack decreases only at exact rows

Given positive integer choices $p_i\le y_i$, put
$z_i=(y_i-p_i)/p_i$ and
$R_i=2^{e_i}p_{i+1}-3p_i-1$. Direct subtraction gives

$$
z_{i+1}-z_i=
\frac{-z_i-(1+z_i)R_i}{3p_i+1+R_i}.
$$

Thus an exact row strictly decreases positive relative slack. This does
not extend to every ordered source assignment. At depth one the simple
rational cycle for $1^7 2^{10}$ has an increasing injective assignment
below its actual values. The evidence constructs the greatest such
assignment by reversing the rank order. It includes $p_4=251,p_5=375$,
giving $R_4=-4$ and a strict increase in $z$. All source classes and all
17 actual literal rows are checked. This cycle fails its prescribed
depth nine, so it is not a counterexample to an adaptive supplier.

Adaptive depth does not locally prohibit the reset either. In the first
high ascent of the actual L10323 witness, all 83 vertices whose next 38
exponents are one admit the strictly increasing assignment

$$
p_i=2^{39}\left\lfloor\frac{y_i+1}{2^{39}}\right\rfloor-1.
$$

Outward rational enclosures certify all floors and 15 strict slack
increases. The first uses
$p_i=6361738544184033279$ and
$p_{i+1}=9542607541398142975$, with $R_i=-2^{39}$.
These are actual adaptive-depth windows of an all-steep cycle, but only
a local assignment; the global assignment still fails at the low dips.

In any adaptive assignment, a negative defect is a negative multiple of
$M_i\ge4H$. Positivity of $p_{i+1}$ then gives
$3p_i\ge M_i+1$, hence $p_i>4H/3$. This localizes resets high in the
cycle without charging them to a global capacity deficit.

There is also an essential zero case: on an actual ordinary cycle,
$p_i=y_i$, every $z_i$ and $R_i$ is zero. Even a global no-reset argument
would at best force exact integrality; it would not exclude an all-steep
integer cycle. Strictness must come from another integer input. For native
$my+c$, the numerator in the displayed slack formula is
$-c z_i-(1+z_i)R_i$. Negative forcing reverses the local drift; changing
the multiplier alone does not. All seven native integer controls have
zero slack and zero defect, so none is excluded by that identity.

## Remaining ordinary gap

The capacity proof needs a deficit of distinct low source classes. Distinct
initial anchors are insufficient when their protected integer paths merge
at another singleton source, as the
[[research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/literal_windows/compatibility|overlap test]] shows. A general ordinary all-steep cycle need not use
these two blocks, have a block-boundary minimum, or have only two low
window words. No proof forces the requisite repetition or capacity deficit
for that general case. The local slack identity supplies none on its zero
case. These are exact remaining gaps, not a refutation of the ordinary
least-cycle supplier or a whole-method obstruction.

The [[theory/g0_cycles/L10327_anchored_block_source_capacity/evidence/_index|exact evidence entry point]] checks the finite constants and diagnostic witnesses above.
