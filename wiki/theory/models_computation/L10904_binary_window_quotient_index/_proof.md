---
name: theory/models_computation/L10904_binary_window_quotient_index/_proof
title: "Rank-two image of a binary window lattice \u2014 proof"
desc: "The complete source functional has an exact rank-two image and index; its norm still requires an integer lift."
tags: []
sources: []
created: 2026-10-29T02:03:08Z
updated: 2026-10-29T02:16:28Z
---

# Rank-two image of a binary window lattice — proof

Use the conventions on the claim card. A row dependence in D would
give a polynomial (X-1)G of degree at most L annihilating epsilon at
L+1 consecutive starts, since T>=L+1. The normal Hankel matrix makes
this impossible. Thus rank D=L. The first L-1 delta rows are likewise
independent, giving rank Gamma=T-L+2.

## The exact kernel and index

Let F=qX-p. A(c)=0 is equivalent to c(lambda)=0. Since F is primitive,
Gauss's lemma says that an integral such c has the form Fh with
h in Z[X], deg h<=T-1. Put a_j=sum_i h_i delta_(i+j). Direct expansion
gives

```text
Fh in Gamma iff q a_(j+1)=p a_j for 0<=j<L-1,
N(Fh)=q a_0.
```

The latter identity follows from qy_(i+1)-py_i=R epsilon_i and
R=p-q; it also holds formally with y_0=0 and the displayed deposits.
Thus A=B=0 exactly when Dh=0. Multiplication by F is injective,
so ker(Phi|Gamma)=F ker_Z D has rank T-L. The image has rank two.

On ker A, the displayed consecutive relations and gcd(p,q)=1 force

```text
(a_0,...,a_(L-1))=k(q^(L-1),p q^(L-2),...,p^(L-1)),
N=q^L k.
```

The attainable integers k are exactly k_D Z. In (A,N) coordinates the
image has first-coordinate group g_A Z and vertical group
q^L k_D Z. A triangular basis therefore has determinant g_A q^L k_D.
Changing coordinates by B=q^T N-y_0 A multiplies that determinant by
q^T. This calculation can use any formal source value, since B is
already defined independently from the word. It proves the index formula.

For an actual integer source the homomorphism (A,B)->Ay_0+B is
nonzero on a rank-two image. Its kernel there has rank one. The full
source-zero preimage consequently has rank T-L+1, not T-L.

## Source price

For c in Gamma, e_j=sum c_i epsilon_(i+j) is constant, say t, for
0<=j<L. With z_j=sum c_i y_(i+j), the affine values u_j=z_j+t obey
q u_(j+1)=p u_j on those L steps. Thus q^L|u_0=N(c).

Iteration of the endpoint recurrence gives

```text
0<=y_i-lambda^i y_0<=lambda^i-1.
```

Adding epsilon_i keeps the source-independent contribution between
zero and lambda^i. This proves |N|<=(y_0+1)H_lambda. The definition of
A gives its bound directly; the same nonnegative contribution proves
|B|<=q^T H_lambda. No unit endpoint or denominator has been dropped.

## An unconditional cofactor lift

First take the narrower degree T'=L+1. The (L-1) by (L+2) matrix
with entries epsilon_(i+j)-epsilon_i, j=1,...,L-1, has full row rank.
For any maximal minor, adjoin a first column of ones and the original
row j=0 of binary entries. Subtracting the first row from all other
rows identifies its determinant with the minor. Replace each other
column by twice itself minus the ones column. The resulting L by L
matrix has all entries in {-1,1}, and its determinant is 2^(L-1)
times the minor. Hadamard's inequality gives the bound

```text
J_L=L^(L/2)/2^(L-1).
```

Choose independent pivot columns. For each nonpivot column the signed
maximal minors give an integral circuit, with each coefficient bounded
by J_L. These circuits span the rational kernel. Since its Phi image
has rank two, two circuits have independent images. Each has height at
most J_L sum_(i=0)^(L+1)lambda^i. For L=1 the empty minor is one and
the circuits are simply the coordinate vectors, so the same argument
applies. Extending by zero gives vectors in Gamma_(T,L) for every
T>=L+1; the change in T multiplies both image coordinates by a power
of q and preserves independence.

Its asymptotic cost is

```text
log2(J_L sum_(i=0)^(L+1)lambda^i)/L
 = (1/2)log2 L-1+log2(lambda)+o(1).
```

The fixed-base bound remains unproved. Even the smallest possible
image index does not give it: when g_A=k_D=1 and an actual source is
present, the image equals {(A,B):Ay_0+B=0 mod q^(T+L)}. This lattice
contains the zero line (1,-y_0); off that line the absolute evaluated
value is already at least q^(T+L). A small image index therefore
recovers the price rather than paying for an integer lift.

The evidence parts `quotient_lifts` and `quotient_index` use four fixed
finite native originals and 26 windows, of which 22 are normal. They
check the image indices, nonzero directions and full original primitive
prices. All observed g_A=k_D=1, which is a finite statement only.
The cofactor bound covers every sampled order through 40 without any
new height theorem; its failure at sampled large orders is not a lower
bound for actual lifts.
