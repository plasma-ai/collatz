---
name: theory/models_computation/L11229_complementary_clock_source_price/_proof
title: "Proof of the complementary clock price"
desc: "The exact alternating-label content and complete 115 coefficient price combine with the ordinary switch identity at a fixed root."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# Proof of the complementary clock price

***

Put p=243, q=128, R=p-q=115, and ell=log2(p/q). The positive
integer clock has y_i=115t_i-9 and labels e_i=9-d_i, so

```text
q y_(i+1)=p y_i+R e_i,   y_i=106 mod115,   y_i>=106.
```

The ordinary homogeneous coordinate y_i+e_i changes its center when
the label switches. Use instead

```text
Z_i=(p+q)y_i+q+R e_i.
```

A direct substitution, retaining the actual next label, gives

```text
q Z_i=p Z_(i-1)+qR sigma_i,
sigma_i=(2e_(i-1)-1) if e_i=e_(i-1), and zero otherwise.
```

Thus alternating labels give a homogeneous step. Equal labels give a
correction with coefficient R. A word of B labels supplies L=B-1 such
steps, and the number d of corrections satisfies d+r=L. This loses
one endpoint step explicitly; no terminal label is invented.

## Exact primitive content and both endpoints

Suppose d>=1. Telescoping gives the full signed zero tuple

```text
(p^L Z_0, -q^L Z_L, R sigma_j q^j p^(L-j) at each correction j).
```

Let m0 be the first correction index and let ml be L minus the last.
The first index is at least one; ml may be zero. The homogeneous
steps before the first correction, including the factor q in that
correction, imply q^m0|Z_0. Homogeneous steps after the last give
p^ml|Z_L. The minimum two- and three-valuations among correction
terms are exactly those of q^m0 and p^ml. Moreover Z_i=9 mod115,
so gcd(Z_i,115)=1. The primes 5 and 23 in each correction coefficient
therefore do not divide the full tuple content. Its full gcd is exactly

```text
g=q^m0 p^ml.
```

Set U=Z_0/q^m0, V=Z_L/p^ml and M0=p^(L-ml)U. The primitive
endpoint relation is q^(L-m0)V=M0+E. Unique minimum two-valuation
makes E nonzero. The correction signs need not alternate, but their
magnitudes decrease by at least q/p between successive indices.
Consequently

```text
0<|E| < R p^(L-m0-ml)/(1-q/p)
       =p^(L-m0-ml+1)<=M0.
```

Every individual correction is smaller than M0. Hence the full
primitive maximum satisfies M0<=M<2M0. The outside parts of its
endpoints are out(U),out(V), and each correction still has outside
part R. Thus, with all terms retained,

```text
P=R^d out(U)out(V)<=R^d U V.
```

The full tuple is nondegenerate as well. Before normalization the sum
of absolute correction terms is less than q p^L. Both endpoint
magnitudes exceed that sum: Z_0>=39454, and y_L>=(p/q)^L y_0
gives q^L Z_L>=39326 p^L. A nonempty correction subsum has a unique
least two-valuation and cannot vanish. A proper subsum containing both
endpoints would leave such a nonempty vanishing complement; a subsum
containing just one endpoint cannot vanish by dominance.

## The full coefficient price

Assume the uniform estimate in the statement for a selected alternating
tuple. Since 115^101<2^700, its coefficient product obeys
R^(101d/100)<2^(7d). The assumed inequality therefore yields

```text
M0<=C(H) 2^(17d) (UV)^(101/100).
```

The endpoint estimate V<2M0/q^(L-m0), together with
log2 M0<=L log2 p+log2 Z_0, gives exactly the same elementary
rearrangement as the ordinary content calculation:

```text
log2 Z_0 >= [(7-ell/100)L-17d-log2 C(H)-101/100]/(102/100).
```

This pays the coefficient of 115 once for each correction. It does
not declare those coefficients or endpoints to be units. When d=0,
q^L|Z_0 gives the needed weaker inequality without any uniform
estimate.

For the ordinary tuple, the general conditional price in
[[theory/models_computation/L11228_exact_switch_content_source_price/_proof|L11228's proof]]
with epsilon=1/100 and kappa=10, and its maximum ratio bounded by 2,
similarly gives

```text
log2 a >= [(7-ell/100)B-10r-log2 C(H)-101/100]/(102/100),
a=115s-d_0.
```

For r=0, q^B|a again suffices. At the source one has
a<=115s and Z_0<115(p+q)s=42665s. Therefore put

```text
D=102/100,
F(H)=log2(42665)+(100log2 C(H)+101)/102.
```

The selected ordinary tuple gives

```text
log2 s >= [(7-ell/100)B-10r]/D-F(H).             (1)
```

The selected alternating tuple, using L=B-1 and d=L-r, gives

```text
log2 s >= [(7-ell/100)B-17(B-r)]/D-F(H).        (2)
```

Replacing L by B here weakens the lower bound by 10+ell/100 before
division by D, so it is valid. The empty-correction cases above also
supply these formulas.

## The selection pays the requested credit

Set h=21/20 and

```text
A=7-ell/100-D(2-ell)=124/25+(101/100)ell.
```

The exact comparison 3^50>2^79 gives ell>9/10, hence A>5869/1000.
If 8r<=5B, subtract (2-ell)B-h r from the right side of (1) before
the source constant. Its numerator is

```text
A B-(10-Dh)r
 >= [5869/1000-(8929/1000)(5/8)]B
 = (2307/8000)B.
```

If 8r>5B, use (2). The corresponding numerator exceeds

```text
(A-17)B+(17+Dh)r
 >= [5869/1000-17+(18071/1000)(5/8)]B
 = (1307/8000)B.
```

Thus either selected estimate yields, even after discarding a positive
margin,

```text
log2 s >= (2-ell)B-(21/20)r-F(H).
```

Multiplication by 100 and g(H)=100F(H)+12 gives the statement. Length
zero is immediate. The same root is used throughout; no new original
is selected at a switch or when changing the coordinate.

## Clock consequence, controls and gap

The exact growth estimate and integer clock consequence are those of
[[theory/models_computation/L11228_exact_switch_content_source_price/_proof|the preceding source-price calculation]]:
R_*>-g(H(s)), and
[[theory/models_computation/L9907_integer_switch_clock/_index|the integer clock drops by at least two along a forward edge]].
They would exclude an infinite path of this restricted map if the
uniform premise were available.

The native chart is x=36t-5: labels e=0,1 have clock residues 19,88
modulo 128 and literal words 1110110,1101110. Positivity and the exact
coset enter the nondegeneracy and content proofs. In the 3x-1 cycle
charts through 5 and 17 the corresponding homogeneous coordinate is
zero. The 5x+1 complete control cycles through 13 and 17 have multiplier
125/128<1; imposing these ternary block words instead changes both
multiplier and tolls. The statement does not transfer to those maps.

The uniform estimate for the selected tuple families is open. Each
family still permits growing correction count. A local three-term
bound is insufficient: in p^m W+e=q^n V with e=+-1, coprime-to-six
W,V and W>=q^n+1, one has V>p^m and WV>max(p^m W,q^n V).
Thus even the local estimate M<=P is automatic there. On a hypothetical
infinite positive history with bounded run lengths, the cofactors grow
and eventually meet that condition. Multiplying local inequalities
retains the growing internal cofactor product; it does not establish
the full-source premise used above.
