---
name: theory/models_computation/tao_power_rate/L14009_variable_inversion_density/charged
title: "Charging carries on individual branches"
desc: |
  In the two later opening tests each mark count pays for the span
  of its own carries. The first 26 bits still use a restricted summand.
tags: []
sources: []
created: 2026-12-20T17:00:48Z
updated: 2026-12-20T17:00:48Z
---

# Charging carries on individual branches

[[theory/models_computation/tao_power_rate/L14009_variable_inversion_density/_index|..]]

***

Use the [initial 26 bits](near.md) and the
[two subsequent tests](windows.md).
The first window still begins at clock 31 and ends at 62. The
second begins at 62 and ends at $b+5$, with $b$ measured after the
five initial doublings. These tests apply to the original input
law. Each uses an independent path from that law and the failure
bound at its own earlier clock, allowing the main sweep to keep its
full ternary precision.

Use the [window policy format](windows.md). In the
[variance sweep](variance.md) the main headers $54,58,64,70$
give $b=88$. Headers $81,100,132$ give $b=110,125,155$
respectively. The numbers $e_{31}=.0658$ and $e_{62}=.00376$ determine
admissible numerators. The last section puts the actual carry
cost into each branch weight.

## Additional shifts

Write $h=31$ or $62$ for the test's starting clock, $m=d-h$,
$B=2^m$, $L=2^{h-5}$. Each comparison here uses its exact width
$m$, with no shortening. We allow high numerators up to
$$
 R(h,q)=3(.693 e_h L-2)-(5\cdot3^q-1)/2 .
$$
In fact the $q$-mark numerator lies below
$B(R(h,q)+(3^q-1)/2)$ for such words, by adding the low marks as
in [the original comparison](windows.md).
The same carry bound therefore applies to every option with
$R(h,q)\ge0$, including the deterministic value $q=0$.

For the ordinary binomial bound with $q>0$, require all unit
classes modulo $3^{q+1}$ to have representatives using $j$ high
marks within $h$ positions, with numerator at most $R(h,q)$.
The largest radius $r$ in the check meets this requirement at
$j=q,q-1,\dots,q-r$. This suffices because the low terms are
divisible by three. We may use either the
[header table](evidence/assets/headers.txt) and $((3/2)^j-1)2^w$
when its width $w\le h$, or the
[minimum numerator table](evidence/assets/independent.txt) when the bound there
is less than $2^h$.

To compute the latter table [independent.cpp](evidence/util/independent.cpp)
fixes $q,j$ and records for each count $k$ from $0$ to $j$
the smallest numerator using $k$ positions so far in each class
modulo $3^{q+1-j+k}$. The initial entry at count zero and
residue zero is zero. Appending the newly available last mark
at position $b$ sends $x$ to $3x+2^b$ and preserves the required
congruence at the next modulus. Update in decreasing order of
$k$, keeping previous minima, and ignore values at least $2^{54}$.
Every retained value is realized by a mask and the output is the
largest minimum over units at count $j$. The last column records
the bound itself.

In addition use the [weighted maximum](peak.md),
with $M$ and $D$ as there. For each high count $1\le j<q$,
$j\le12$, independently choose a width $2j\le t\le h$ such that
$((3/2)^j-1)2^t\le R(h,q)$. Use only the first $t$ high slots,
weight $1/D(t,j)$, and maximize over this choice, omitting the
term if necessary. We obtain the unnormalized height
$$
 \left\lfloor 3^q\left(M(m,q)
 +\sum_j \max_t\frac{2M(m,q-j)M(t,j)}{D(t,j)}\right)\right\rfloor .
$$
The proof applies because the low mask already fixes $j$.
Every such mask still has total weight at most one across all
its accepted high completions and slices. When $j=0$ use the
original all-low contribution with weight one. Combine this
height with the ordinary radius by the same
[rounding rule](peak.md) with no
exceptional slices. The policy check uses exact integer powers.

## Charging individual branches

The [148 opening policies](evidence/assets/charged.txt) put the
cost of a carry into the reference weight of its branch. There is
no further carry charge. Retain the
first 26 bits estimate, including its $.0018$ term, and the usual
charge for truncation at the cutoff.

Choose a separate high numerator bound $R_q$ on each branch.
At $h=62$ keep $R_q=R(62,q)$. At $h=31$, for
$q=1,\ldots,12$ use the entry $(q,j)$ of [independent.txt](evidence/assets/independent.txt)
with $j$ given in order by
$$
  1,1,2,3,3,5,5,6,6,7,8,10.
$$
Any further branches still use $R(31,q)$. Apply the preceding
radius and weighted maximum check with these bounds, omitting
ineligible branches.

For $q>0$ allow carry span
$$
       C_q=2+\tfrac13(R_q+(5\cdot3^q-1)/2),
$$
and for $q=0$ put $C_0=1$ since its translation is fixed. Let
$A_q$ denote a weight in the file, in the usual units. Use the
reference measure $A_q$ times uniform in the
[entropy minimization](sweep.md),
and put $a_q=\lfloor 2^{56}A_q L/(L+C_q)\rfloor/2^{56}$
for the profile comparison. In particular $A_q$ is the weight used
in the clock recursion.

In the [row inequality](sweep.md)
the enlarged sum defining $G_{q,z}$ is over an interval that can
depend on $q$, as the comparisons with each $G_{q,z}$ are separate.
Its mean over $z,j'$ is at most
$(1+C_q/L)\pi_q/A_q$ for $A_q>0$, where $\pi_q$ is the probability
of that branch under the optimizer. The tested profile therefore
gives
$$
       \mathbb E_z I_z
       \le\sum_{A_q>0}a_q(1+C_q/L)\pi_q/A_q
       \le1 .
$$
Thus Jensen's step costs no further carry charge. The cap term and
the relative entropy bound on continuation costs are unchanged.
