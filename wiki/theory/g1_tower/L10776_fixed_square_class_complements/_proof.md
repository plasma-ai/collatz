---
name: theory/g1_tower/L10776_fixed_square_class_complements/_proof
desc: |
  Signed root-height bounds and a fixed-field Subspace specialization,
  with degree-normalized local products and every exceptional line resolved.
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/g1_tower/L10776_fixed_square_class_complements/_proof

***

Write $X=A^uH$, $Y=3^k$, $R=X/Y$, $\delta=|R-1|$, and
$Yz=ca^2$. All logarithms are natural.

## Uniform root height for both signs

The exact numerator bound of
[[theory/g1_tower/L10773_equal_clock_small_inverse/_index|L10773]] gives

$$\frac{ca^2}{H^2}=\frac{Yz}{H^2}
 \le\frac{H-1}{H^2}\frac{1+AH/Q}{|R^2-1|}
 <\frac{1/H+A/Q}{\delta}. \tag{1}$$

The signed clock separation from
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]] gives
$\delta>1/(1080k^{14})$. For the positive sign one can replace 1080
by 540; for the negative sign retain the factor two from
$1-\exp(-x)>x/2$ for $0<x<1$; when $x\ge1$, use
$1-\exp(-x)>1/2$. Since $H\ge2$ and $A<Q$, (1) yields

$$a<41Hk^7. \tag{2}$$

In both signs $H<Y$. For the positive sign, the integer clock gives
$H\le((Q+1)/A)^u<Q^u$; for the negative sign $X<Y$ suffices.
L10773 also gives $H>Q$ at $d\ge256$, so $E\ge3$.
The exact valuation $ca^2\equiv s+H\pmod{2H}$ forces $a$ odd and
$c\equiv s\pmod8$. Since $c$ is squarefree,

$$v_3(a)\ge\frac{k-v_3(c)}2\ge\frac{k-1}2. \tag{3}$$

These are necessary conditions on one positive integer complement. Rational
periodic points do not supply the integer cofactor or the divisibility (3).

## Fixed field, places and forms

Fix $c,s$ and put $F=\mathbb Q(\sqrt{s/c})$. Its degree is one or two.
The congruence $c\equiv s\pmod8$ makes $s/c$ a square in
$\mathbb Q_2$; hence two splits in the quadratic case. Let $S$ consist
of every infinite place of $F$ and every place above two and three.

Use the classical Subspace Theorem in
[[../library/levin_2019_gcd_vojta_blowups/_index|Levin (2019), Theorem 2.6,
with the normalization in section 2.3]]. In dimension two it states that
for fixed independent forms $L_{1,v},L_{2,v}$ at each $v\in S$ and
$\varepsilon>0$, outside finitely many proper $F$-linear subspaces,

$$\sum_{v\in S}\sum_{i=1}^2
 \log\frac{|P|_v}{|L_{i,v}(P)|_v}
 <(2+\varepsilon)h(P)+O(1). \tag{4}$$

Absolute values have local-degree weights divided by $[F:\mathbb Q]$;
in particular $\prod_{v\mid p}|a|_v=p^{-v_p(a)}$ for rational integers
$a$. The field, forms and set of places in (4) are fixed.

At every infinite place and place over three, take the forms $x,y$.
At a place $v$ over two, take $x-\alpha_v y,y$, where $\alpha_v$ is
one of the two signs of $\sqrt{s/c}$. Choose the sign for which
$v_2(a-\alpha_v)=E-1$ in the corresponding completion. Such a sign
exists: the two factors of $a^2-s/c$ have valuations one and $E-1$,
since their difference is twice a unit and their product has valuation $E$.

The sign choices have only finitely many patterns. Partition the points
according to that pattern before applying (4); on each part the two forms
at every place are fixed and independent. This is not an application with
moving coefficients or varying number fields.

## Local product and exceptional lines

At $P=(a,1)$, $h(P)=\log a$, and the product of the forms is exactly

$$\mathcal P=
 \prod_{v\in S}\prod_{i=1}^2|L_{i,v}(a,1)|_v
 =\frac{2a}{H3^{v_3(a)}}. \tag{5}$$

The infinite places contribute $a$; the places over three contribute
$3^{-v_3(a)}$; and the places over two together contribute $2/H$.
The same normalization holds for an imaginary quadratic field: its complex
place has the corresponding local degree two.

From (2), (3) and $H<3^k$,

$$\mathcal P<82k^7 3^{-(k-1)/2},\qquad
a<41k^7 3^k.$$

Therefore $\mathcal P a^{1/4}\longrightarrow0$ as $k\to\infty$.
For example its fourth power is bounded above by
$82^4\cdot41\cdot9\,k^{35}/3^k$, which tends to zero.
The sum of $\log|P|_v$ over $S$ is $\log a$, so the left side of
(4) is $2\log a-\log\mathcal P$. For sufficiently large $k$ it
exceeds $(2+1/4)\log a$ by an unbounded amount. Apply (4) with
$\varepsilon=1/8$. Thus all sufficiently large such points belong to
finitely many proper $F$-linear subspaces of $F^2$.

A proper linear subspace contains at most one point $(a,1)$: a nonzero
equation $\lambda a+\mu=0$ either fixes $a$ or has no such point.
There are consequently only finitely many possible $a$. For each one,
$3^k\mid ca^2$ bounds $k$. This proves the claim. A finite union over
fixed square classes preserves finiteness.

## Scope and verification record

The field $F$ and its local root forms change when the squarefree kernel
$c$ changes. The proof supplies no bound uniform in those changes.
It allows arbitrary new prime factors in $a$ and is therefore not a
fixed-prime-support argument. The natural-five root and CRT algebra is
checked, but the numerical root-height estimate (2) is asserted only for
three; no unproved five-map logarithm measure is imported.

This is an author-recorded specialization of the published Subspace
Theorem. Theorem 2.6 was checked against printed page 512 of Levin's 2019
publisher copy, and the absolute-value and height normalization against
printed page 508. The primary transcription supplies the surrounding
section 2.3 setting. The classical theorem's proof is not rederived.
The
[[research/spine_potential/g1_tower_kill_l527/periodic_structure/evidence/_index|shared
finite evidence]] checks the exact root parametrization, signed height
inequalities at retained clocks and all six control cases. It is neither
an independent verification nor a finite substitute for (4).
