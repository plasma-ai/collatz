---
name: theory/g0_cycles/L1139_global_pair_capacity_obstruction/_proof
desc: >-
  Exact cycle-product bounds, summable smooth-weight pair kernels,
  complete bounded-height counts and a dyadic analytic tail prove the
  global support-capacity obstruction.
tags: []
sources: []
created: 2026-10-24T23:04:00Z
updated: 2026-10-24T23:04:00Z
---

# theory/g0_cycles/L1139_global_pair_capacity_obstruction/_proof

All notation is as on the [claim card](_index.md). The proof is
author-recorded and has no independent verification warrant.

## The sufficient count and its exact scope

Unweighted pair residues belong to the even subgroup when $M$ is
even, and otherwise to the full group. This group has size
$g=M/\gcd(M,2)$ and is preserved by negation. If

$$
|B_M(h)|+|B_M(M-h)|>g,
$$

then $B_M(h)$ meets $-B_M(M-h)$. Two witnessing pairs give a
positive four-sum $R<M$ with $R\equiv0\pmod M$. Its denominator
is prime to six, so $H(R)\le R/M<1$.

For the weighted point pool $\{s x_i:s=2^u3^v,\ u,v\ge0\}$,
the same argument uses the full group of size $M$. These are only
sufficient criteria. Sparse opposite supports can meet without their
cardinalities summing to more than the ambient size.

A finite positive rational smooth-weight certificate can be multiplied
by a common smooth factor to clear its coefficient denominators without
changing $H$. This observation does not identify certificate existence
with the capacity inequality. The capacity theorem concerns the stated
integer-weight pool and every smooth modulus after such normalization.

## Reciprocal height obstructs unweighted capacity

The literal recurrence $2^{e_i}x_{i+1}=3x_i+1$ gives, on multiplying
around the cycle,

$$
\Lambda:=\log(2^A/3^K)
 =\sum_i\log\left(1+\frac1{3x_i}\right)>0.
$$

Write $S=\sum_i x_i^{-1}$ and $\delta=D/3^K$. For $x_i\ge1$,
the strict inequality $\log(1+t)>t/(1+t)$ for $t>0$ gives
$S<4\Lambda<4\delta$. Also

$$
\kappa_0:=\sum_{i\le j}\frac1{x_i+x_j}
 \le\frac{K+1}{4}S<(K+1)\Lambda,
$$

because $(x+y)^{-1}\le(x^{-1}+y^{-1})/4$, with the diagonal
included. If $N(h)$ counts labelled unordered phase pairs whose sum
is below $h$, then $N(h)<h\kappa_0$. Thus

$$
\frac{|B_M(h)|+|B_M(M-h)|}{g}
 <2\kappa_0<2(K+1)\Lambda<2(K+1)\delta.
$$

Consequently $2(K+1)D\le3^K$ prevents this capacity criterion for
every word in that cell whose states are at least one. In the
$(A,K)=(485,306)$ cell the right side is strictly between 0.6279
and 0.6280, by exact integer-power comparison. On $Z$ the direct
fixed-denominator reciprocal enclosure gives $\kappa_0<0.028$.

## The infinite smooth-weight kernel

Keep labels $(i,s)$ even when weighted values coincide. Put

$$
T=\sum_i x_i^{-1/2},\qquad
W=\sum_{u,v\ge0}2^{-u/2}3^{-v/2}
 =\frac1{(1-1/\sqrt2)(1-1/\sqrt3)}.
$$

The unordered kernel $\kappa_w=\sum_{\alpha\le\beta}
(y_\alpha+y_\beta)^{-1}$ includes its diagonal. Apply
$(y+z)^{-1}\le(2\sqrt{yz})^{-1}$ first to the ordered sum,
and then add half the diagonal sum. Since
$\sum_{u,v\ge0}2^{-u}3^{-v}=3$, this proves convergence and

$$
\kappa_w\le\frac{W^2T^2}{4}+\frac{3S}{4}.
$$

Cauchy–Schwarz gives $T^2\le KS$. The elementary bounds
$1/\sqrt2<5/7$ and $1/\sqrt3<7/12$ give $W<42/5$. Therefore

$$
\kappa_w<\left(\frac{441K}{25}+\frac34\right)S
 <\frac{1764K+75}{25}\Lambda
 <\frac{1764K+75}{25}\delta.
$$

There are finitely many weighted points below any fixed height, and
their unordered pair count below $h$ is less than $h\kappa_w$.
Dividing the two complementary bounds by $M$ proves the second
general inequality on the card. In particular,
$(1764K+75)D\le25\,3^K$ prevents full-group weighted capacity.
For $(A,K)=(301994,190537)$ its ratio is strictly between 0.86
and 0.87. Exact integer powers certify positivity and both endpoints.
This is a conditional obstruction throughout that cell, not an assertion
of a P/U-free word there.

This upper kernel bound is greater than one on $Z$, so it does not
prove the assertion for $Z$. The next argument uses cumulative counts.

## Complete finite count on Z

Reconstruct every $\rho_i$ directly from its rotated sum, with the
five swaps specified on the card. Exact checks give
$(A,K,m)=(485,306,110)$, $D>0$, and $x_{\min}>2048$.
Coprime $A,K$ imply that the word cannot be a proper power.

Let $N_M$ count labelled unordered pairs, with repetition, of points
$s x_i$ whose sum is strictly below $M$. For every real $0<h<M$,

$$
|B^w_M(h)|+|B^w_M(M-h)|\le2N_M.                 \tag{1}
$$

Repeated values and repeated residues only increase this upper bound.
For each smooth $M\le2^{32}$, enumerate exactly those weights with
$s\rho_i<MD$, retaining the phase and weight labels. Sort their
numerators. For each index $i$, binary search finds the first index
$j\ge i$ whose numerator is at least $MD$ minus numerator $i$.
Every earlier index at least $i$ gives one pair; all later indices fail.
This counts every allowed unordered pair exactly once, including equal
entries, with the strict height inequality.

The weight enumeration is complete: every contributing weight satisfies
$s\le\lfloor2^{32}D/\rho_{\min}\rfloor$. Enumerate powers of two,
then powers of three at each such power, stopping only at that bound.
There is no independently truncated exponent window. Moduli with
$M\le2x_{\min}$ have no contributing pair. The remaining 288 smooth
moduli satisfy

$$
\max_{M\le2^{32}}\frac{2N_M}{M}
 =\frac{19541}{49152}<0.398.
$$

The maximum occurs at $M=1179648$, with 777 labelled points and
$N_M=234492$. The retained executable check recomputes these counts;
no cached success report is a premise.

## Analytic tail at every remaining modulus

Suppose $2^{32+j}\le M<2^{33+j}$ with $j\ge0$. Each point
$s x_i<M$ has $s<2^{22+j}$, because $x_i>2^{11}$. From
$3>2^{3/2}$, its exponents satisfy $u+3v/2<22+j$.
Place a unit square at each eligible nonnegative integer pair $(u,v)$.
These disjoint squares lie in the triangle

$$
U,V\ge0,\qquad U+3V/2<25+j,
$$

of area $(j+25)^2/3$. Hence the number of labelled weighted points
is at most $B_j=306(j+25)^2/3=102(j+25)^2$, and
$2N_M\le B_j(B_j+1)$.

The base inequality is

$$
B_0(B_0+1)=4064126250<4294967296=2^{32}.
$$

For successive terms, $(B_{j+1}+1)/(B_j+1)<B_{j+1}/B_j$, so

$$
\frac{B_{j+1}(B_{j+1}+1)}{B_j(B_j+1)}
 <\left(\frac{j+26}{j+25}\right)^4
 \le(26/25)^4<2.
$$

Induction gives $2N_M<2^{32+j}\le M$. Combining this with the
finite count and (1) proves the strict failure of weighted capacity
at every smooth modulus and every complementary real cut.

The same exact reconstruction gives
$0.00262698<H(x_{151}+x_{159}+x_{169}+x_{170})<0.00262699$.
Thus capacity fails while a sparse arithmetic match exists. Nothing in
the proof prevents a selector based on that arithmetic match.

## Integrality and controls

If the phases belong to one integer orbit, all nonzero smooth-weighted
sums lie in $\mathbb Z[1/6]$ and have integer $H\ge1$. This is
where a supplied certificate would contradict integer closure. Rational
word identities and height bounds alone do not assert that integrality.

The actual positive and negative $3x+1$ controls, the positive $3x-1$
cycles through 5 and 17, and the positive $5x+1$ cycles through 13 and
17 all remain admitted. The proof of the real product identity uses
the literal positive forcing and multiplier three. Negative states
fail its positive-height hypothesis; changing the forcing or multiplier
changes that identity. The elementary integer norm bound itself holds
for every control, with primes 2 and 5 for multiplier five. The evidence
checks their exact odd itineraries and 1848 weighted quartets. The
obstruction concerns a counting supplier and excludes no control cycle.
