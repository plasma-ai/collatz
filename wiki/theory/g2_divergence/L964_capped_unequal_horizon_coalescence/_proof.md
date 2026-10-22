---
name: theory/g2_divergence/L964_capped_unequal_horizon_coalescence/_proof
desc: |
  A shifted maximal-run map, three compatible congruences and a
  strict gain inequality give actual capped coalescence paths with
  a smaller positive start at a longer horizon.
tags: []
sources: []
created: 2026-10-21T20:38:45Z
updated: 2026-10-21T20:38:45Z
---

# theory/g2_divergence/L964_capped_unequal_horizon_coalescence/_proof

This proves the
[[theory/g2_divergence/L964_capped_unequal_horizon_coalescence/_index|construction]]
at author standing.

## Exact maximal-run coordinates

Fix B>=2 and put

\[
 a=3^B-2^B,\quad d=3^B-2^{B+1}>0,\quad
 \lambda=\frac{3^B}{2^{B+1}}>1,\quad c=\frac ad.
\]

Both a and d are odd and coprime to three. If a positive integer x
has depth B, its actual next B steps are odd and the following step
is even. Their composition is

\[
 F_B(x)=\frac{3^Bx+a}{2^{B+1}},\qquad
 F_B(x)+c=\lambda(x+c).                         \tag{1}
\]

Indeed after i<=B odd steps the value plus one is
`3^i(x+1)/2^i`, so the successive depths are B,B-1,...,1,0.
The last halving gives (1).

More generally, if x is integral and

\[
 dx+a=2^{(B+1)t}V,\qquad t\ge1,\quad V>0,
                                                               \tag{2}
\]

then its first t blocks are actual copies of `1^B0`, provided the
displayed starts are positive. At a start with a remaining block,
reduction modulo `2^(B+1)` gives

\[
 x\equiv-a d^{-1}\equiv 2^B-1\pmod{2^{B+1}},
\]

since `d=3^B-2^(B+1)` and `a=3^B-2^B`. This is exact depth B,
not merely a formal parity choice. Iterating (1) proves the assertion.

## Compatible congruences

Put H=(B+1)r and K=Br. The elementary binomial induction

\[
 v_3(4^{3^t}-1)=t+1\quad(t\ge0)
\]

starts at `4-1=3`; cubing an integer `1+3^l u` with `3` not
dividing u increases its difference-from-one valuation by exactly
one. Therefore e=`2*3^(K-1)` makes
`v_3(2^e-1)=K`, so `h=a(2^e-1)/3^K` is an integer and a unit
modulo three.

The number lambda increases with B, and at B=2 it is 9/8.
The exact inequality `9^6>2^19` shows `(9/8)^6>2`.
Thus j=6e satisfies `lambda^j>2^e`, although any j with that
strict inequality is permitted.

The moduli d, `2^S` and `3^(Bj)` are pairwise coprime. Invert the
power of two in each nonvacuous congruence and apply the elementary
Chinese remainder construction. It gives one solution class U
modulo `d*2^S*3^(Bj)`. Taking sufficiently large positive members
makes

\[
 A=\frac{2^e U-h}{3^{Bj}}
\]

a positive integer. No upper bound on the first positive solution
is needed.

## The three positive integers

The congruence `2^H U=a mod d` makes n integral. Since
`3^B=2^(B+1) mod d`, it also makes y integral. Define m as in
the statement. Its integrality follows from

\[
 3^{B(r+j)}A
   =2^e3^KU-a(2^e-1)
   =d\,2^e y+a.                               \tag{3}
\]

Reduce (3) modulo d, replace `3^(B(r+j))` by
`2^((B+1)(r+j))`, and obtain the required numerator divisible
by d. The reasoning is also valid when d=1, where divisibility
is vacuous.

As r+j>=2 and A>=1,
`2^((B+1)(r+j))*A > a+d`, so m>1. Also (3) implies y>0,
because `3^(B(r+j))*A>a`. The size comparison is

\[
 \frac{m+c}{n+c}
 =\lambda^{-j}
   \left(2^e-\frac{a(2^e-1)}{3^KU}\right)
 <2^e\lambda^{-j}<1.                          \tag{4}
\]

Both shifted values are positive; hence m<n, and n>1 follows.

Equation (2), first with V=U and t=r, realizes the path from n
to y. With V=A and t=r+j it realizes the path from m to `2^e y`
by (3). The e further halvings are actual even steps. All values
are positive: the maximal-run map increases positive values, and
the final halvings end at positive y.

Each maximal-run block has depths B through zero by the proof of
(1); the extra halving inputs are even. Finally `U=0 mod 2^S`
and S>=B+1 make `y=-a/d mod 2^(B+1)`, which is exact depth B.
Thus the shared endpoint also respects the cap. This proves all
the claimed parity, integrality and guard statements.

Increasing U by `d*2^S*3^(Bj)` increases n by
`2^(H+S)*3^(Bj)`. Positivity excludes only an initial segment of
this progression, proving the final assertion.

## The precise limit of the conclusion

For a least member n of a hypothetical whole-future capped
divergent class, a positive capped predecessor m<n of any future
value would give a contradiction. The construction gives such a
predecessor only when the required congruences hold for that actual
start and endpoint. The Chinese remainder theorem chooses new
integers; it does not impose those congruences on a previously
fixed orbit. Consequently (1)--(4) do not prove the SAT exclusion.
