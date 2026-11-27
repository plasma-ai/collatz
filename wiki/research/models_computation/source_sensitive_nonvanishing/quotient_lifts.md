---
name: research/models_computation/source_sensitive_nonvanishing/quotient_lifts
title: "Mixed-sign lifts after bounded-mass selection fails"
desc: "The source image has an exact rank-two index, but a uniformly cheap nonzero lift and its original-root credit remain open."
tags: []
sources: []
created: 2026-10-29T02:03:08Z
updated: 2026-10-29T02:03:08Z
---

# Mixed-sign lifts after bounded-mass selection fails

***

Keep p=243,q=128,R=115,lambda=p/q and one positive ordinary source
q y_(j+1)=p y_j+R epsilon_j with epsilon_j in {0,1}. At a finite
prefix retain every endpoint through T+L. Define

```text
Gamma_(T,L)={c in Z^(T+1):sum_i c_i epsilon_(i+j)=t(c), 0<=j<L},
N(c)=sum_i c_i(y_i+epsilon_i),
H_lambda(c)=sum_i |c_i|lambda^i.
```

The exact source price is

```text
q^L | N(c),       |N(c)| <= (y_0+1)H_lambda(c).
```

The sharper constant y_0+1 follows from the endpoint recurrence; it
does not remove the source height. The actual nonzero quotient is
Gamma/(Gamma intersect ker N). Its rational rank is one whenever N
is not identically zero. A short vector of Gamma may still lie in
ker N, so the norm of a nonzero lifted representative is the issue.

## Exact image and its unpriced lift

[[theory/models_computation/L10904_binary_window_quotient_index/_index|L10904 gives the complete rank-two image formula]].
For normal L, meaning det(epsilon_(i+j))_(0<=i,j<=L)!=0, and T>=L+1,
write Phi(c)=(A,B), where

```text
A=sum_i c_i p^i q^(T-i),       Ay_0+B=q^T N(c).
```

The source-factor kernel has rank T-L, but the actual source-zero
kernel has rank T-L+1. The additional image line is B=-y_0 A.
The image determinant is q^(T+L)g_A k_D, with both exact integer
indices defined on the claim card. Small scalar indices cannot supply
a small lifted coefficient vector. In particular, if g_A=k_D=1,
the image equals the congruence lattice Ay_0+B=0 modulo q^(T+L),
which contains (1,-y_0) and has evaluated size at least q^(T+L) off
that zero line.

Two precise candidate bounds remain open:

- **Q64, source-conditioned:** every hypothetical infinite positive
  ordinary y-source has unbounded normal L for which Gamma_(2L,L)
  contains c with N(c)!=0 and H_lambda(c)<=64^L.
- **Q2-64, word-only and stronger:** at every normal L of every binary
  prefix of length 3L, Gamma_(2L,L) contains two vectors with linearly
  independent Phi images, each of height at most 64^L.

An infinite positive source has unbounded normal indices by the
[finite-valued recurrence argument](window_selection.md). Q2-64 supplies
a nonzero actual evaluation because two independent images cannot both
lie on its zero line. Q64 then gives 2^L<=y_0+1 at unbounded L, a
contradiction. This is qualitative exclusion in the full positive
y-domain, without imposing the physical coset y=106 modulo115.
Conversely, exclusion of all sources in that domain makes Q64 vacuous,
so the conditional Q64 statement is equivalent to that exclusion.
Physical GE exclusion alone is not shown to imply it, and no strictly
weaker keystone status is asserted.

Neither proposal by itself gives the effective finite-index control
or uniform original-root credit needed for the common clock floor T1.
That quantitative obligation remains part of the target, not a promised
consequence of a qualitative contradiction.

## First tests and the exact cofactor limit

The retained tests use one unchanged original for each of three
144-digit tapes: seeded binary digits, Thue digits, and a period-31
word with its digit at 95 changed. They test L=4,6,8,12,16,24,32,40.
The unchanged L4292 source adds L=4,6. Of the 26 windows, 22 are
normal. All windows have a computed nonzero vector meeting 64^L;
all normal windows have two independent images meeting that bound.
Exact HNF checks give g_A=k_D=1 in those 22 windows. These are
finite checks, not universal index or height theorems.

The chosen signed mass on the seeded tape reaches 1717, so this test
does allow growing mass. At L=40 its weighted log-height is about
45.80. The exactly restricted primitive relation instead has weighted
log-height about 77.32 and coefficient norm 78743509508380. A cheap
wide vector is not assumed to survive row restriction.

The small tests are already covered by an unconditional cofactor
bound from L10904. On the narrower lattice with T=L+1, two independent
images have lifted heights at most

```text
U_L=(L^(L/2)/2^(L-1)) sum_(i=0)^(L+1)lambda^i.
```

Exact squared comparisons give U_L<=64^L at all sampled orders
through 40 and at 100,1000,4000,4500. This particular upper bound
exceeds 64^L at 4600,5000,10000. Its asymptotic exponent contains
(1/2)log2 L. Failure of that bound is not a lower bound for actual
lifts and does not refute Q64 or Q2-64.

The full convolution Gram determinant could retain more information
than this scalar bound, but no lift theorem from it is proved. At a
shortened recurrence boundary B=2h, the multiplicity in L10895 is
m=B-2h+1=1, giving the ceiling 2^h(h+1)^(h/2). Homogenizing constant
columns may add a degree and make the boundary still worse. The
desired fixed base below 16384/243 does not follow. Exact row
restriction supplies no additional consistent rows. A bound on a
mixed-sign lifted representative, using the wider binary matrix or
additional ordinary-source structure, is the remaining link.

## Failed repairs and what survives

[[theory/models_computation/L10902_bounded_mass_source_nonvanishing/_index|L10902 proves nonvanishing below a fixed mass cap]]
and a backward no-return implication below mass 243. These conclusions
do not supply growing term count. Combining two source-factor zero
relations cannot leave their ideal; an exact native pair has no
nonzero primitive combination of signed mass below 243.

[[theory/models_computation/L10903_light_binary_window_selection/_index|L10903 refutes the light word-only supplier]]
by a computable word with no small constant relation on any sufficiently
large window. This is not L10901: the latter allows growing coefficient
mass and a liminf along normal indices. It remains open.

[[theory/models_computation/L10905_nonnegative_binary_window_selection/_index|L10905 refutes nonnegative selection at every normal index]]
for every fixed linear width. The separating family has quadratic
room, distinct shorter windows and both normality conventions. Its
positive-coefficient failure persists at every coefficient height.
The same family has an explicit mixed-sign filter of signed mass two
and positive actual evaluation. Thus widening a positive cone does
not repair the selector, while the mixed-sign question survives its
first test. Neither refutation supplies an infinite ordinary source
or rules out an additional integrality-forced word property.

## Original-coordinate price and residual consumers

At the unchanged physical integer n=36t_0-5, y_0=115t_0-9, retain

```text
A_n=115A,       B_n=251A+36B,
A_n n+B_n=36q^T N(c),
g=gcd(A_n,B_n), K=7(T+L)+2-v2(g).
```

Only after this identity is the entire content g removed. The resulting
primitive evaluated value remains nonzero and divisible by 2^K.
None of the retained finite forms is smaller than 2^K. At L4292,L=6,
the selected X^4 direction has a 149-bit value at guaranteed precision
72; the full supplied gamma still evaluates to zero at precision126.
Symbolic sourcefulness and actual nonvanishing remain distinct.

The [source-height target](source_identities.md) retains the USU estimate
on the full signed staircase and the common GE clock floor. The
[applications](applications.md) retain the entire nonunit reset endpoint,
all growing unit terms, arbitrary H1 tapes, cofinal selection, and the
existing paid L527 consumer. C additionally needs universal generation
and occurrence of a useful primitive form at the unchanged original.
All three block exclusions and every other L528 class remain open.
Native [failed-exit re-entry](native_reentry.md), guarded long-donor
payment and [common-endpoint control](common_endpoints.md) have their
separate missing suppliers.

The purely binary quotient and separator results do not themselves
distinguish ternary from quinary dynamics. Their positive expanding
source consumer does: the complete signed controls have zero centered
leading constant, and the quinary native cycles have multiplier125/128.
Quinary GE uses3125/128 with its own deposits and guards; its degree-2L
weighted price has negative margin. No ternary price is transplanted.
