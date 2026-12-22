---
name: theory/models_computation/L14001_small_universal_maps/derivation/reset14/separation
title: Why these sets require both 2 and 7
desc: |
  At a prime absent from the modulus, progressions with opposite
  answers separate at finite precision. The full sets at 14 force both
  primes, even allowing errors of density zero.
tags: []
sources: []
created: 2026-12-17T19:58:07Z
updated: 2026-12-17T19:58:07Z
---

# Why these sets require both 2 and 7

***

**Claim for the map at 14.** Let $H$ be the full set of seeds reaching 1 in the
[[theory/models_computation/L14001_small_universal_maps/derivation/reset14/_index|modulus-14 construction]]
with a complete source. Its complement $I$ consists of the divergent seeds.
Suppose a fixed residue-affine map $F$ of modulus $m$ answers membership in $H$
or $I$ by reaching 1 or by divergence. Even allowing a fixed residue-affine
input map before $F$ and errors on a set of natural density zero, $14\mid m$.
Both maps must be total on the positive integers.

We prove a general separation result and apply it to two families of
progressions. This argument concerns the sets on their original inputs. General
computable encodings may change the minimum.

## Separation at a prime absent from the modulus

**Theorem.** Let $F$ be a total positive-integer map, rational affine on each
residue modulo $m$. Fix a prime $q\nmid m$. Use either of these two predicates
on starting integers.

* Some iterate equals 1.
* The orbit is bounded.

Fix $L\ge1$ coprime to $q$ and a residue $a\bmod L$. Consider all tails of
progressions
$$
 x\equiv a\pmod L,\qquad x\equiv b\pmod{q^e},\qquad x\ge X_0,
 \tag{1}
$$
on which the predicate has a constant answer. Allow arbitrary $b,e\ge0$ and
arbitrary thresholds $X_0$. There is a single finite $h$, depending only on
$F,q,L,a$ and the predicate, such that **no two opposite-answer progressions
have representatives congruent modulo $q^h$**.

In other words, on homogeneous progressions only finitely many digits at an
absent prime can matter. The proof extracts the bound from one yes progression.
The theorem does not say that the predicate itself depends on finitely many
digits on arbitrary integers. It applies equally to divergence by
complementation, since a nonrepeating positive-integer orbit tends to infinity.

## Shadowing a finite word

A row slope is nonnegative by positivity on its infinite progression, and its
denominator divides $m$ by integrality at two consecutive elements of that
progression. If a trajectory from $x$ uses $r$ rows with product of slopes $s$,
then for every nonnegative multiple $u$ of $m^r$,
$$
 F^r(x+u)=F^r(x)+su. \tag{2}
$$
Indeed before step $i+1$, $0\le i<r$, the difference is divisible by $m^{r-i}$.
In particular $sm^r$ is an integer. All nonzero products have nonnegative
$q$-valuation.

If there is no yes progression there is nothing to prove. Otherwise take a point
$x$ on a yes progression with exponent $e_0$. All $x+Lq^{e_0}n$ with $n\ge0$ are
yes.

## Reaching the point 1

Take the first hit from $x$ at time $r$. Write $s$ for the slope product. If
$s=0$, (2) gives a whole yes progression $x+Lm^r n$. This meets every tail (1)
by CRT, so there are no opposite answers.

Otherwise put
$$
 B=sm^r Lq^{e_0},\qquad h=v_q(B).
$$
By (2), $B$ is a positive integer. Every $1+Bn$ hits 1. Indeed $x+m^r Lq^{e_0}n$
is yes by construction. It cannot have hit 1 before time $r$, since its
intermediate values are at least the corresponding values from $x$. At time $r$
it is exactly $1+Bn$.

Now take **any** yes point $y\equiv a\bmod L$ and write $r',s'$ for its first
hit time and slope product. Put $B'=B/q^h$. Every point
$$
 y+ m^{r'}L B' q^h n,\qquad n\ge0,
$$
hits 1. Its value at time $r'$ lies in $1+B\mathbb N_0$ by (2), including when
$s'=0$. Since $q\nmid m L B'$, this progression meets every tail (1) having a
representative congruent to $y\bmod q^h$. That proves the reachability
assertion.

## Bounded orbits

Choose a preperiod $r$ and period $d\ge1$ of the orbit from $x$, and let $s$ be
the product of slopes around the period. For any $k\ge1$ and nonnegative $u$
divisible by $m^{r+kd}$,
$$
 F^{r+kd}(x+u)=F^r(x+s^k u). \tag{3}
$$
Here $s^ku$ is an integer divisible by $m^r$, so this follows by (2) on both
sides. The two starting points have the same boundedness answer.

* If $s=0$ or $s=1$, all $x+Lm^{r+d}n$ are bounded, by (3) and the periodicity
  at $x$. They meet every (1).
* If $s\ne0$ and $v_q(s)>0$, choose $k$ with $k v_q(s)\ge e_0$. Every $u$
  divisible by $Lm^{r+kd}$ gives $s^ku$ divisible by $Lq^{e_0}$. Thus (3) again
  gives a progression of bounded points meeting every (1).

It remains that $s$ is a positive rational $q$-unit other than 1. There exists
$b\ge1$ such that positive powers of $s$ attain every residue equal to 1 modulo
$q^b$ at every higher precision. Indeed take $w=s^{q-1}$ for odd $q$ or $w=s^2$
for $q=2$, and $b=v_q(w-1)$. This is finite, and at least two for $q=2$. By
binomial expansion $v_q(w^{q^j}-1)=b+j$, so at precision $q^l$ for $l>b$ the
order is exactly $q^{l-b}$, the size of the indicated subgroup.

Take $h=e_0+b$. Suppose a no progression and a yes progression have
representatives $y,z$, respectively, with $y\equiv z\bmod q^h$. Then
$v=v_q(y-x)<e_0$, since otherwise the no progression would meet the original yes
tail by CRT. Consequently $(z-x)/(y-x)$ is a unit congruent to 1 modulo $q^b$.
At a common precision $q^l$ greater than both progression moduli at $q$ and
$q^h$, choose $k\ge1$ with
$$
 s^k(y-x)\equiv z-x\pmod{q^l}.
$$
Now take $u$ arbitrarily large with
$$
 u\equiv y-x\pmod{q^l},\qquad u\equiv0\pmod{Lm^{r+kd}} .
$$
This CRT is possible since $k$ is already fixed and $q\nmid mL$. Then $x+u$ lies
in the no tail and $x+s^ku$ in the yes tail. Equation (3) is a contradiction.

The proof needs a point on a yes tail together with its hit time or eventual
cycle. Deciding whether a proposed tail is homogeneous remains a
separate question.

## Allowing errors of density zero

The separation result still holds if each progression is assigned the answer
taken by a set of relative natural density one on that progression. The errors
on distinct progressions need not be related. Every subprogression inherits
relative density one, and two compatible congruences intersect in a progression
of positive relative density in each.

Choose $x$ with the actual yes answer on the original yes progression. In the
hitting argument, $1+Bn$ now hits for a density-one set of indices $n$. When
comparing opposite progressions close modulo $q^h$, choose $y$ in the asserted
yes progression with that low residue and the actual yes answer. This is
possible by restricting to a subprogression. Its displayed translates still hit
with density one, since the image is either constantly 1 or a subprogression of
$1+Bn$. Thus a density-one no progression is impossible at the same low residue.

For boundedness, every use of (3) with $s>0$ compares two nonconstant increasing
progressions as $u$ runs through the chosen CRT class. Hence density-one
statements on the two sides hold simultaneously for a density-one set of
indices. The case $s=0$ already gives agreement with the cycle exactly.

In particular, a global error set of natural density zero cannot affect the
application below, since it has relative density zero on every individual
progression.

## The two necessary primes

Use the sequence in Section 6 of the
[[theory/models_computation/L14001_small_universal_maps/derivation/reset14/_index|scalar construction]].
Its answer at $j$ is membership of $v_7(j)$ in $S_0$. Both answers occur for
arbitrarily large $j$ since every valuation occurs infinitely often and $S_0$ is
complete. Use the constants and notation of that construction here. The
following visits occur before the computation could halt.

### The prime 7

At the decision point vary $\mu$ over all sufficiently large integers satisfying
the two marker congruences in that proof. Both required residues are independent
of $j$. This gives a tail with step $2^{k+3}7^{a+UX_j+1}$ on which the answer is
constant. Its residue modulo $2^{k+3}$ is independent of $j$ by the same
congruences and the constancy of $X_j$ modulo $2^{k+3}$. At 7 all these tails
approach $C-J$ since $X_j$ tends to infinity. Apply separation with $q=7$ and
$L=2^{k+3}$. Opposite answers agree to arbitrarily high precision at 7, so
$7\mid m$.

### The prime 2

The initial ordinary A operation is followed by halving. Let $X'_j$ be the
result of that halving. It tends to infinity since the active numerator is at
least $X_j$. Just before the first transfer after the H subtraction, the
translated integer has form
$$
 o_H-J+2^{v_j}\nu_j,\qquad v_j=h_H+sUX'_j.
$$
The unit $\nu_j$ is computable from that finite prefix. Replace it by any
sufficiently large integer with the same residues modulo $2^{k+3}$ and 7. The
two markers at the H exit agree. Every subsequent update multiplies them by
specified units and all decisions use only these precisions. Hence each such
tail has the original answer. Its step is $7\cdot 2^{v_j+k+3}$. The common
residue modulo 7 is $-J$ because the transfer uses column zero. At 2 the tails
approach $o_H-J$. Apply separation with $q=2$ and $L=7$ to get $2\mid m$.

In each case a density-zero error set leaves the required answer on a subset of
relative density one on every tail. Exchanging the roles of yes and no, or using
divergence in place of boundedness, leaves the pair of opposite answers at
arbitrarily high precision.

## A preliminary residue-affine change of input

Allow a preliminary map $R$ that is rational affine on residues modulo any fixed
$l$ and takes positive integers to positive integers. This includes any fixed
finite number of preliminary steps of residue-affine maps. For the latter
assertion, the composition of maps of moduli $u,v$ is affine modulo $uv$ by (2).

Take either family above with absent prime $q$. Its progressions have steps
$Lq^{e_j}$ and common residue at $L$, and all of them approach a common integer
$A$ at $q$. Write $l=l' q^f$ with $q\nmid l'$ and set
$L'=\operatorname{lcm}(L,l')$. Refine the common residue modulo $L$ arbitrarily
to one modulo $L'$, leaving the $q$-part untouched. The tails remain nonempty by
CRT. For all sufficiently large $j$ they now lie on one common branch modulo
$l$, since they agree with $A$ modulo $q^f$.

A constant branch cannot preserve opposite labels even with errors of density
zero. If the slope is $s>0$, the images are entire progression tails, with steps
$$
 (s L'q^f) q^{e_j-f}.
$$
Here $sL'q^f$ is an integer. Their fixed part prime to $q$ has a common residue
since all refined starts agree modulo $L'q^f$. Their $q$-coordinates still
approach a common limit by the affine formula. On this branch the progression
indices and image indices correspond one to one, so the labels still hold with
relative density one. Thus they violate the separation theorem exactly as
before. In particular, the lower bound also applies to any attempt to translate
the input, change its scale, or recode it by a finite table before testing it on
a smaller map. An arbitrary computable input reduction is outside this argument.
