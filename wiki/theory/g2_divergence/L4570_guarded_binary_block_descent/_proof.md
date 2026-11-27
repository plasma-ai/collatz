---
name: theory/g2_divergence/L4570_guarded_binary_block_descent/_proof
title: "Proof: Complete guards for contracting block recodings"
desc: "The full seed identity gives conditional integer descent; a real expansion of one half supplies arbitrarily strong ternary rules, while an invariant odd guard prevents automatic application."
tags: []
sources: []
created: 2026-10-27T20:58:30Z
updated: 2026-10-27T20:58:30Z
---

# Proof: Complete guards for contracting block recodings

***

Write P=243, Q=128, D=P-Q=115 and rho=Q/P. The binary macros
1101110 and 1110110 give the coordinate y=(115z+172)/36,
where z=x+1. The original positive sources are exactly y=107 mod 115,
y>=107. Their macro recurrence is Qy_(j+1)=Py_j-Ds_j.
The original coordinate and source-center relation are supplied by
[[theory/g2_divergence/L4396_binary_center_source_identity/_index|L4396]].

For an infinite binary tape s its 2-adic seed is

```text
Y(s)=(D/P) sum_(i>=0) s_i rho^i.
```

An ordinary positive y has that tape precisely when y=Y(s) in Z_2.
For a finite prefix of length L, the exact condition is equality
modulo Q^L. Indeed iterating the recurrence gives
Q^L y_L=P^L y-D R(s), and P is odd. The branch residues are 0 or 1
modQ, and F(y)>y>1, so a positive integral starting value with those
residues gives a positive actual history, not just a formal tape.

## The block identity and complete guard

Let H=(P^k-Q^k)/D and use the notation in the statement. Since
P=Q modulo D, equal Hamming weights give

```text
R(A)-R(U)=0 modD,
b0=Q^(k-1)(k-2 wt(U)) modD.
```

Thus b0 is a unit modulo D, as is its divisor g. Both a0,b0 are
odd, so g is odd and divides R(A)-R(U). Consequently h is an
integer multiple of D and b-a=2h. The reduction makes a,b coprime,
and hence h,b coprime. Reducing b0 modulo P and Q gives respectively
(1-2U_(k-1))Q^(k-1) and (1-2U_0)P^(k-1); both are units.
Therefore gcd(b,DPQ)=1.

For either paired block B->B' (U->A or their complements),

```text
b R(B')=a R(B)+h H.
```

Summing the blocks geometrically, in either the real or the 2-adic
completion, gives Y(output)=(aY(input)+h)/b. In particular the
identity edits infinitely many digits when the input requires it;
it is not an equal-tail finite edit.

For an ordinary input y, rewrite ay+h=by-h(2y-1). Since
gcd(h,b)=1, output integrality is exactly b|2y-1. When integral,
y'=(ay+h)/b satisfies y'=y modulo D, because h=0 and a=b
modulo D and b is a unit there. Also

```text
y'=1/2+(a/b)(y-1/2),    0<a/b<1.
```

For y>1 it follows that 1/2<y'<y. The original class then forces
y'>=107. An infinite legal input in the stated block language gives
an infinite legal positive output by the exact 2-adic identity.
Minimality of a least infinite source would forbid this conjunction
of the input language and the guard; neither premise is forced here.

For a finite compatible prefix, extend it arbitrarily in the block
language, including its possibly partial last block. The actual seed
and the formal extended seed differ by a multiple of Q^L in Z_2.
Since b is odd, their affine images also differ by a multiple of Q^L.
An integral output therefore has all L prescribed legal letters.
This finite statement requires only the prefix and the full guard;
it does not require an integer realization of the arbitrary extension.

## Arbitrarily strong rules for the ternary constants

Here rho>1/2, so the intervals rho[0,1] and
(1-rho)+rho[0,1] cover [0,1]. Choose a real binary expansion of 1/2
using these contractions. For example, at tail value e take s=0 when
e<=rho and s=1 otherwise, then replace e by (Pe-Ds)/Q.
Every new tail remains in [0,1].

This expansion cannot be eventually periodic. Any eventually periodic
value has denominator dividing a product of a power of P and some
P^j-Q^j, all odd; it cannot be1/2. In particular both digits occur
infinitely often. For a length-k prefix B let v(B)=R(B)/H. The real
values of B followed by its actual tail and B repeated forever differ
by at most rho^k, so v(B) tends to1/2. It never equals1/2 since H
is odd. Choose A=B or its complement so v(A)<1/2. If w=wt(A), put
U=0^(k-w)1^w. Then

```text
v(U)=rho^(k-w)(1-rho^w)/(1-rho^k) -> 0.
```

Both w and k-w tend to infinity, even when the complement choice
varies. Infinitely many k satisfy gcd(k-2wt(B),115)=1. Otherwise
the integer walk k-2wt(B), whose increments are +1 or-1, eventually
stays among the multiples of 5 or 23. Every three consecutive integers
include a unit modulo 115, so each connected component of those
nonunits has at most two vertices. The walk must then alternate in a
two-vertex component, forcing the expansion's digits eventually to
alternate. That contradicts its nonperiodicity. Complementation changes
the sign of k-2wt(B) and preserves its gcd with 115.

Along those infinitely many indices, eventually v(U)<v(A)<1/2.
The construction already proved gives

```text
a/b=(1-2v(A))/(1-2v(U)) -> 0.
```

This proves existence for the stated constants. In particular it uses
the unit-gap property of 115, in addition to rho>1/2. It is not a
claim for every pair of rational multipliers. Since a is a positive
integer, the reduced denominators b of such a sequence tend to infinity.

The concrete eight-letter rule U=00011111, A=01111010 has

```text
a=154564182113051, b=75442930863944731,
h=37644183340915840,
2Pa=75118192506942786 < b.
```

It therefore contracts by less than 1/(2P).

## Guard invariance and the minimum consumer

At block boundaries set v_j=2F^(kj)(y)-1 and let epsilon_j indicate
whether the block is U or its complement. The block recurrence gives

```text
Q^k v_(j+1)=P^k v_j+D b0(1-2epsilon_j).
```

Since b divides b0 and gcd(PQ,b)=1, gcd(v_j,b) is invariant.
Waiting along this same code cannot make a missing guard appear.
Moreover, b|2y-1 at a fixed positive y forces b<=2y-1. The existence
of arbitrarily large formal denominators gives no cofinal family of
usable descents at that fixed seed.

For a depth-n original cell r<P mu_n with source l, L4396 yields

```text
l < r/(P/Q)^n+1 < P a_(2n)+1.
```

Both l and a_(2n) are107 modulo 115, so
P a_(2n)-l=19 modulo 115 and hence l<=P a_(2n)-19.
If the known 2n-letter prefix and full guard of the eight-letter
rule held, the finite-prefix result would supply 2n legal letters
from the positive original-class integer l', with

```text
l' < l/(2P)+1/2 < a_(2n).
```

The last inequality uses a_(2n)>=107. This contradicts the definition
of the source minimum. It excludes the conjunction of these extra
hypotheses for such a cell; it does not assert that a cell with both
endpoints extendible satisfies either extra hypothesis.

## Complete source cost and controls

The original z-coordinate pullback is

```text
z'=(a z-308(h/D))/b.
```

For the three-letter rule 001->010 and 110->101 it is
z'=(44329z-39424)/73769. A known output residue r'=z' mod 2^N gives
the complete pair (a,-308(h/D)-b r'), evaluating to b(z'-r').
The evidence retains the entire gcd and checks nonzero evaluation
on the same indices as the precision. The positive three- and
eight-letter examples yield no positive guaranteed primitive surplus.
Deleting b or suppressing its contribution to the constant is not
permitted by the identity.

For the quinary macros P=3125, Q=128, D=2997, class 881, the same
three-letter identity remains a conditional guarded descent. The
strong-contraction argument does not transfer: rho<1/2, and any
binary real value v<1/2 must start with 0 and satisfy v<=rho. Thus
every positive complement-centered contraction in this construction
obeys a/b=(1-2v(A))/(1-2v(U))>=1-2rho=2869/3125.
The signed positive-cycle and source-zero controls remain part of
the owning evidence; no zero form is used as a nonzero certificate.
