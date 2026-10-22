---
name: theory/g1_tower/L749_relative_slab_subspaces/_proof
desc: |
  A near-evaluation factor puts whole contact subspaces in the
  relative slab; an integer box count prices many directions.
tags: []
sources: []
created: 2026-10-20T20:00:29Z
updated: 2026-10-20T20:00:29Z
---

# theory/g1_tower/L749_relative_slab_subspaces/_proof

***

Use the notation of
[[theory/g1_tower/L749_relative_slab_subspaces/_index|L749]].
For a polynomial T set N(T)=sum_j |T_j|2^(-j).
This norm satisfies N(zT)=N(T)/2.

## The relative bound

Let f=Dz-x+1 and A=D/2-x+1. Since x<D/4,

```text
N(fT)>=N(DzT)-N((x-1)T)=A N(T),
A>D/4>x=2^a.
```

At q=x/D, f(q)=1. Therefore every nonzero Q=G S satisfies

```text
|Q(q)|=|S(q)|<=N(S),
N(Q)>=A^h N(S),
|Q(q)|/N(Q)<=A^(-h)<2^(-ah)<=4^(-M)/4.
```

Here q<1/2 bounds |S(q)| by N(S), and ah>=2M+2.
On the other hand,

```text
(2q)^M/(1-2q)>4^(-M).
```

Thus every such Q is in the strict bad slab. This estimate does
not use the contact equations or the coefficients' integrality.

Neither z nor Dz-x divides G: G(0)=(1-x)^h is nonzero and
G(q)=1. Dividing a common z^v or a common power of Dz-x from a
pair therefore leaves G in its denominator. The same relative
bound applies to the resulting denominator. Its retained contact
is K=M-v, and
(2q)^K/(1-2q)>4^(-M), since 0<2q<1 and K<=M.
This proves persistence under the stated cancellations.
It does not claim invariance under removing G itself.

## Many affordable directions

Write S=sum_(j<V)s_j z^j, Q=GS and P=(QH_M)_(<=L).
The contact equations are

```text
sum_(j<V) A_(n,j)s_j=0, L+1<=n<M,
A_(n,j)=[z^(n-j)](G H_M).
```

They form an integer matrix with r rows and V columns.
Since c_i<=2^(M-1) and the sum of absolute coefficients of G
is (D+x-1)^h, every matrix entry has absolute value at most B.

Let W be the real span of all integer kernel vectors in [-J,J]^V,
and let s=dim W. Map the integer box {0,...,J}^V by this matrix.
There are at most

```text
(2VBJ+1)^r <= (2VB+1)^r (J+1)^r
```

possible images. Differences of two points in any fiber lie in W.
A projection onto some s coordinate positions is injective on W,
so every fiber has at most (J+1)^s points. Consequently

```text
(J+1)^V <= (2VB+1)^r (J+1)^(r+s).
```

If s<V-r-E, then V-r-s>=E+1, contrary to
(J+1)^(E+1)>(2VB+1)^r, which is the definition of E.
Thus s>=max(0,V-r-E).

The map S -> (P,GS) is injective. For each spanning vector,
the convolution bounds give

```text
height(Q)<=J(D+x-1)^h<=JB,
height(P)<=VJB.
```

The resulting span has the stated dimension and affordable
generators. The relative estimate already covers its every
nonzero real member, even members exceeding the height bound.

When L<=M-2, the normalized integer kernel imposes
Q_j=beta_j W_j with beta_j=c_(L+1)/c_(L+1-j).
Multiply every constructed pair by c_(L+1). Then

```text
W_j=c_(L+1-j)Q_j
```

is integral, where Q_j on the right is the unscaled
coefficient. The normalized kernel equations are exactly
the scaled contact equations. This common nonzero scalar
changes neither the span nor relative failure and increases
height by at most 2^(L+1).

## Actual scales

At the stated scales, log_2 D=(log_2 3)d and
a=log_2 D-O(1). Also M/d tends to infinity. Hence

```text
h=O(M/d),
log B=(M-1)log 2+h log(D+x-1)=O(M),
log(J+1)=(M/4+O(1))log D,
E=O(M/d).
```

The constants are independent of the choice word. Since
V-r=2L+2-M-h, the lower bound is
2L+2-M-O(M/d), positive eventually. Finally,

```text
VJB<=D^(M/4) exp(O(M)).
```

Thus the large bad span uses exactly the permitted exponential
coefficient allowance, rather than a larger power of D.
The additional normalization factor 2^(L+1) has the same
allowed exponential size.

## Constant-word boundary

When all c_i=1 and L<M-1, contact implies

```text
(1-z)P-Q=0 mod z^M.
```

The left side has degree at most L+1<M, so it vanishes identically.
All contact pairs are (R,(1-z)R) with deg R<=L-1; the space has
dimension L.

For h<L, the pairs
(G R,(1-z)G R), deg R<=L-h-1, form a subspace of dimension
L-h. Its monomial basis has height at most
2(D+x-1)^h=exp(O(M)). All its nonzero rows fail by the first
part of the proof. Removing its general polynomial gcd instead
leaves (1,1-z). For M>=2,

```text
|1-q|/N(1-z)=(1-q)/(3/2)>1/2,
(2q)^M/(1-2q)<1/2.
```

So this remaining row succeeds. This is an explicit reason the
bad-subspace theorem cannot be read as a disproof of a supplier.

This is an author-recorded proof by Plasma AI. The finite evidence
checks boundary algebra and specified witnesses, not the unbounded
box-count argument.
