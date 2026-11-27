---
name: theory/g2_divergence/L1023_dense_p5_boundary_family/_proof
title: Proof of the dense P5 past-boundary family
desc: Exact rooted ancestry, the dyadic-band inequality, and elementary unit-group lifting give all finite future cylinders.
tags: []
sources: []
created: 2026-10-25T02:11:14Z
updated: 2026-10-25T02:11:14Z
---

# Proof of the dense P5 past-boundary family

***

Use the notation of [[theory/g2_divergence/L1023_dense_p5_boundary_family/_index|L1023]].
The shortcut map becomes multiplication by 3/2 at odd x and the
map z -> (z+1)/2 at even x, after setting z=x+1. An anchor of
exact depth d has d odd steps and then one even step, giving f_d.
An inverse g_d is admissible precisely when it is an integer at
least four; since its odd quotient is (2z-1)/3^d, its depth is d.
Every admissible inverse strictly decreases the positive anchor,
so maximal past is finite.

## Maximal ancestry

If both inverses exist, g_2(z)=(3/2)g_3(z), and g_2(z) is divisible
by three. Such an anchor has no predecessor because 2g_2(z)-1 is
not divisible by three. The depth-three branch already has odd
count three, exceeding the entire depth-two alternative. Therefore
choosing the largest admissible depth at each point maximizes past.

For i=0,...,a define

```text
Y_i=(28*27^i*16^(a-i)-8)/11.
```

Both 27 and 16 equal 5 modulo 11, which has order five, and
28*5^a-8=0 modulo 11 when a=1 modulo 5. Thus every Y_i is an
integer. Direct substitution gives

```text
Y_0=R_a,
f_3(Y_i)=Y_(i+1)  for i<a,
v_2(Y_i)=3       for i<a,
v_2(Y_a)=2,
f_2(Y_a)=7(3^(3a+2)-1)/22=Z_a.
```

All these numbers are positive. R_a is 1 modulo 3, so it has no
predecessor; every Y_i with i>=1 is 2 modulo 3. The depth-three
inverse at each intermediate point returns Y_(i-1), and its
alternative depth-two branch has no past. At the final point,
`2Z_a-1=9Y_a/4` has 3-adic valuation exactly two. The final inverse
is uniquely of depth two. This proves the asserted maximal root,
word, odd count k=3a+2, and time 4a+3.

## Boundary at the endpoint's own scale

For any positive admissible predecessor u=g_d(z) with z in D,
`z/2<u<z`: for d=3 the first inequality follows from 5z>16,
and for d=2 it follows from 7z>8. Hence the dyadic band changes
by at most one. Since consecutive upper band endpoints differ by
a factor two, less than three, their K thresholds differ by zero
or one. Thus kappa is always in {0,1}.

Put Q=3^k and A=2^(b(Z_a)+1). The explicit endpoint gives

```text
Q/9 < Z_a < A <= 2Z_a < Q.
```

It follows that K_b(Z_a) is k-1 or k, so s is one or zero.
For s=0, the boundary inequality follows from kappa<=1. If s=1,
minimality of K implies A<Q/3. The predecessor is

```text
U=Y_a=(8Z_a-4)/9=(28Q-72)/99 > Q/6 > A/2.
```

The strict inequality only needs 69Q>432 and holds since k>=20.
As U<Z_a<A, both points are in the same band. Thus kappa=0 and
s=1<2-kappa. This proves the precise first-boundary inequality.
It does not assume that the endpoint has a long future.

## Elementary dyadic lifting

Fix M>=3 and r divisible by four. The desired congruence is

```text
3^(3a+2) = 1+22r/7  (mod 2^(M+1)).
```

Division by seven denotes its modular inverse. The right side is
1 modulo 8. For even a=2t the left side is 9*729^t. Elementary
squaring, starting with v_2(729-1)=3, gives

```text
v_2(729^(2^j)-1)=j+3  for j>=0.
```

Consequently 729 generates the subgroup of residues equal to one
modulo eight in the units modulo 2^(M+1), of order 2^(M-2).
There is a unique t modulo 2^(M-2), hence a unique even a modulo
2^(M-1). The Chinese remainder theorem combines this with
`a=1 mod 5`. Adding multiples of `5*2^(M-1)` supplies arbitrarily
large a>=6. This proves the residue assertion.

## Exact future words and exits

For a depth word w, compose the full affine returns:

```text
2^T y=3^O z+E,
T=sum_(d in w)(d+1),  O=sum_(d in w)d,
E(empty)=0,
E(w d)=3^d E(w)+2^(T(w)+d).
```

Prescribing terminal depth e requires and suffices for the cylinder

```text
z = (2^(T+e)-E)*3^(-O)  (mod 2^(T+e+1)).
```

For a nonempty w, this residue has exact depth equal to its first
letter. One can invert from a terminal number of depth e in the
2-adic integers: every inverse g_d has exact depth d. The resulting
congruence also makes every intermediate forward numerator divisible
by its full power-of-two denominator. Thus a positive ordinary
integer in the cylinder follows the specified blocks as actual
integer iterates, and remains positive. For the empty word the
congruence simply prescribes the initial depth.

For e=2 or 3 the initial residue is divisible by four and the
lifting result supplies arbitrarily large family members. In these
cases all intermediate and terminal anchors lie in D, so the full
future word has the claimed meaning.

To obtain exact future time 4ell, prescribe `w=3^ell 2` and terminal
depth e=1. The same lifting works because the nonempty word starts
at depth two or three. Its first ell depth-three blocks end in D;
the last depth-two block exits D. Since the exit block is excluded
from the future-time count, the exact time is 4ell. This establishes
unbounded finite futures without producing an infinite one. ∎

## Integrality and controls

The root and endpoint are literal positive integers for each
parameter, and the greedy ancestry is their actual history. The
parameter changes with the prescribed cylinder. A 2-adic limit of
these seeds is not one positive ordinary integer, so neither
compactness nor the density assertion proves a divergent orbit.

For an odd multiplier q and additive sign c, the shift
`z=(q-2)x+c` gives `f_d(z)=(q^d z+c*2^d)/2^(d+1)`.
Thus 3x-1 changes the offset sign, the root formula, and the
positive-growth argument. Its cycle through x=5 has z=4 fixed
under the depth-two block. For 5x+1 the multiplier is five and
z must lie in the integer lattice 1 modulo 3. The displayed
base-three family is not a family for either control map.
Finite affine identities on both control cycles are checked in
the linked evidence. None of the theorem's conclusions excludes
a divergent orbit of either control map.
