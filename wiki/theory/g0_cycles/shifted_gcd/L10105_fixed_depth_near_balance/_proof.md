---
name: theory/g0_cycles/shifted_gcd/L10105_fixed_depth_near_balance/_proof
title: "Mechanical closing values and the exact fixed-depth obstruction"
desc: "Rotation cancellation and bounded discrepancy produce primitive rational controls above every fixed local residue floor."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# Mechanical closing values and the exact fixed-depth obstruction

***

Write a_t=3^t/2^(t+8), T=sum t_j, B=T+8m, D=2^B-3^T. The positive
cyclic solution of R_t(u)=a_t*u+1/8 is supplied by L2760 when D>0.
Its numerator N is computed by N_0=0, B_0=0 and

    N_(j+1)=3^t_j*N_j+2^(t_j+5+B_j),
    B_(j+1)=B_j+t_j+8.

## Coprime mechanical words have no closing cancellation

For 0<n<m and gcd(m,n)=1, let

    t_j=13+floor((j+1)n/m)-floor(jn/m).

The gcd of D with a cyclic numerator is unchanged by rotation: successive
numerators satisfy 2^(t_j+8)N_next=3^t_j*N+2^(t_j+5)D, and D is coprime
to six. Rotate the word by r=n^(-1) modulo m. The residues jn modulo m
increase by one, so exactly two consecutive letters on the circle change,
exchanging 13 and 14. Rotate both words to put the exchange first. The
two-letter intercept numerators differ by

    (3^14*2^18+2^40)-(3^13*2^19+2^40)=2^18*3^13.

The common suffix multiplies this by a power of three. A divisor of both
D and the first numerator divides both rotation numerators, hence divides
this product of powers of two and three. Therefore gcd(D,N)=1, for
either sign of D. When D>0, it is congruent to five or seven modulo eight,
so D>1 and the cyclic point is not an ordinary integer.

This is the full-rotation defect argument of L2734 applied to these return
maps. It does not distribute divisibility over a sequence of arbitrary
local swaps.

## Uniform bounds on every cyclic phase

Put eta=(B ln2-T ln3)/m>0. In any cyclic interval of h letters, the
sum of the mechanical letters differs from h*T/m by less than one.
Splitting off complete periods extends the assertion to every h>=0.
It follows that the product of the corresponding h multipliers lies
between (2/3)exp(-h*eta) and (3/2)exp(-h*eta).

The positive periodic solution is the convergent sum of all past forcing:

    u_j=(1/8) sum_(h>=0) product of the preceding h multipliers.

Thus at every phase

    1/[12(1-exp(-eta))] <= u_j <= 3/[16(1-exp(-eta))].

In particular u_j>1/(12*eta). Define

    beta=(21 ln2-13 ln3)/ln(3/2).

The integer comparisons 3^13<2^21 and 3^14>2^22 give 0<beta<1.
If beta were rational, its defining equality would equate a nontrivial
integer power of two with one of three, so beta is irrational. For every
sufficiently large odd prime m, take n=floor(beta*m). Then 0<n<m,
gcd(m,n)=1, and

    0<eta=(beta-n/m)ln(3/2)<ln(3/2)/m.

Consequently the minimum over all cyclic u_j tends to infinity along these
primes. No equidistribution assertion is needed.

## Fixed-depth congruences and ordinary floors

For the next L returns, the full input condition is a residue modulo a
power of two with exponent at most 22L. The previous L returns give a
residue modulo a power of three with exponent at most 14L. These follow
by composing the forward maps or their inverses. L2760's rational cyclic
values have the exact local valuations, so their residues are compatible.
Since D is prime to six, reduction of u_j modulo these powers is defined.

The Chinese remainder modulus is at most 2^(22L)*3^(14L). Its least
positive representative is at most that modulus, even when the residue is
zero. Choosing m large enough that every u_j exceeds both this bound and
F proves the asserted residue-floor conditions. Any fixed additional
collection of congruences with bounded modulus can be included in the same
way, provided its specified rational residues are defined and compatible.

This proves an obstruction to that relaxation. It proves nothing against
adaptive depth, the full divisor D, or an ordinary-specific argument that
uses more than these congruences and floors.

## One primitive literal cycle, and its shifted gcd

The low path for a letter t is 1^t; the high path is

    (1,1,1,1,1,3,3,1,3,3),7,1^(t-12),3.

L2759 exchanges their roles. Since m is odd, two traversals join the
paths to a single closed literal walk of length 2T. Each intervening
shifted coordinate is an increasing affine function of its starting
u_j, from one of the two finite templates t=13,14. Their positive slopes
and u_min tending to infinity make the literal minimum greater than one
for all sufficiently large chosen m.

There are m occurrences of exponent seven and n occurrences of the cyclic
marker (7,1,1,3). Any repetition count of the literal exponent word divides
both counts, so it is one. Exact valuations then show the literal cycle is
primitive as well.

The common denominator is D. Indeed its starting numerator is 6N-D,
which is coprime to D, and every literal row preserves reducedness because
D is coprime to six. At every phase n_i+D=6U_i for an integer U_i, so
G is a multiple of six. Conversely the literal row gives

    2^e_i(n_(i+1)+D)=3(n_i+D)+(2^e_i-2)D.

Because gcd(G,D)=1, G divides every 2^e_i-2. All e_i are odd and an
exponent three occurs, so their gcd is six. Hence G=6. These are positive
rational controls satisfying the shifted-gcd bound, not counterexamples
to it.
