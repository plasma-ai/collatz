---
name: theory/models_computation/sparse_transport/L8088_binary_hankel_defect_anisotropy/_proof
desc: "Complete author argument and exact limitations."
tags: []
sources: []
created: "2026-10-28T00:00:00Z"
updated: 2026-10-28T03:12:43Z
---

# theory/models_computation/sparse_transport/L8088_binary_hankel_defect_anisotropy/_proof

***

## The projected integer lattice

Let b(X)=1+X+X^3. Write C for the w by w cyclic Hankel matrix of its
binary coefficient block, padded to length w. Group coefficients of a
kernel vector by their residue modulo w. Before the flip, its image is C
times these grouped sums. The flip at s=D+w-k affects precisely columns
D-k+1,...,D, in rows w-1,...,w-k respectively. Thus, up to reversal, the
last k coefficients must belong to

    Lambda_k={v in Z^k : (0,v) belongs to C Z^w}.

Conversely, every such v lifts: the first w, unaffected coefficient columns
can realize any required grouped sum. The projection is onto and does not
increase l1 norm. Any full rational span of the contact kernel projects
onto a full rational span of Lambda_k.

Reversing the columns of C turns it into multiplication by b in
Z[X]/(X^w-1). Cyclic shift moves the last k positions to the first k.
Consequently Lambda_k identifies with

    {v in Z[X], deg v<k : v=0 in Z[X]/(b,X^w-1)}.

## Exact index and a directional lower bound

The rational-root test makes b irreducible. Its real root is alpha=-r,
where r^3+r=1 and 2/3<r<7/10. Its other roots are conjugates beta and
bar(beta), of modulus R with R^2=1/r>1. No root has modulus one, so C
is invertible. Multiplication by alpha^w-1 on the free rank-three ring
Z[alpha] has determinant Norm(alpha^w-1). Hence its quotient has order

    D_w=|det C|=|Norm(alpha^w-1)|.

For k>=3 the first k monomials contain an additive basis of Z[alpha];
they map onto the quotient. This proves [Z^k:Lambda_k]=D_w exactly.

The subspace of degree-<k multiples of b has dimension k-3. Every full
rational span of Lambda_k therefore contains v not divisible by b. For
that v, v(alpha)=(alpha^w-1)h(alpha), where h(alpha) is a nonzero
algebraic integer. Its nonzero integer norm has absolute value at least
one. With H=||v||_1,

    D_w <= |Norm(v(alpha))| <= H^3 R^(2(k-1)).

Here |v(alpha)|<=H and |v(beta)|,|v(bar(beta))|<=H R^(k-1).
For all sufficiently large w the product over the three roots also gives

    (1/8)R^(2w) <= D_w <= 8R^(2w).

Thus H>=(1/2)R^(2(w-k+1)/3). For k=w/2 this grows exponentially,
whereas D_w^(1/k) remains bounded. The same lower bound applies to a
member of every full integer rational-kernel span by the onto projection.

## Exact limitation

This disproves the determinant-root upper estimate, not every exponential
price bound. Its lower exponent is smaller than the one permitted by the
native arithmetic consumer. Removing an appropriate terminal portion of
this word can restore cheap relations. No infinite positive integer orbit
is constructed. Finite exact index and attained-price calculations use
w=12,24,48,72,96,128; the proof, rather than those samples, supplies the
infinite counterfamily.
