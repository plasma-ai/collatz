---
name: theory/models_computation/unit_return_trace/L8127_literal_height_quotient/_proof
title: "Literal height quotient and arithmetic refinement — proof"
desc: "Argument, exact scope and controls for the stated proposition."
created: "2026-10-27T21:42:00Z"
updated: 2026-10-27T21:59:39Z
---

# Literal height quotient and arithmetic refinement — proof

***

Let T(n)=oddpart(3n+1), V_H={3,5,...,H}, for odd H>=3. The height-truncated forward map F_H on the free integer group Z[V_H] sends an internal vertex to its literal successor when that successor is in V_H, and to zero otherwise. Retain terminal and upper exits as separate labels before passing to this relative group.

Repeatedly reduce an odd n=4k+1 to the smaller odd k>=1, writing R(n) for the result. Since 3(4k+1)+1=4(3k+1), T R=T. Put C_H={R(n):n in V_H}. The class with representative 1 is internal when it contains 5; it is different from the literal terminal boundary point 1.

For a class c retain its ordinary integer carrier Y(c)=T(c). Its quotient successor is R(Y(c)) only when 1<Y(c)<=H. Otherwise retain the literal terminal or upper exit. This gives U F_H=Fbar_H U for the quotient U:Z[V_H]->Z[C_H].

Choose one representative in V_H from each class. The differences from these representatives form a basis of K=ker U. Two identified vertices have exactly the same successor, including its exit, so F_H K=0. Thus the two-term complex and chain map are

    C_1=K --inclusion--> C_0=Z[V_H],  F_1=0, F_0=F_H.

The quotient is split over Z, and H_0=Z[C_H], H_1=0. The block form derives

    det(I-z F_H)=det(I-z Fbar_H),
    tr(F_H^j)=tr(Fbar_H^j), j>=1.

No fixed-point count is used to define either trace. A quotient cycle c_i lifts by using the actual vertices Y(c_(i-1)). They are distinct because their R-values are the distinct c_i, and T R=T verifies every lifted edge. Conversely a genuine cycle has no two vertices with the same successor, so it projects injectively. Cycles are preserved exactly.

## Heights and the pair 25,19

The quotient path from 19 has class labels 19,7,11,17,3,1 and terminal boundary 1. Its six carriers are 29,11,17,13,5,1. The first edge from 25 has carrier 19. Consequently the unique exit-time corrections satisfy w_H(25)=7, w_H(19)=6 for every H>=29, directly from these arithmetic identities.

The carrier cannot be replaced by its reduced label. At H=19, the true edge 19->29 exits, although R(29)=7 lies inside. The four calibration heights have 5,21,85,341 such hidden exits. Their quotient sizes are respectively 96,384,1536,6144.

## Height refinement and return at a new maximum

Whenever a finite solution of w_H(n)-w_H(Tn)=1 with zero boundary exists, it is the unique first-exit time: summing on a cycle would be impossible, and finite-path induction proves uniqueness. If e_H(n) is finite, with exit X, and e_H'(n) is finite for H'>H, then

    e_H'(n)=e_H(n)+1_{H<X<=H'} e_H'(X).

This is concatenation at the literal exit; it does not establish either finiteness assumption. For production three each upper exit is at most (3H+1)/2<2H+1. Every new cycle at level 2H+1 is exactly a cycle of the first-return map to (H,2H+1]. This condition is the cycle problem stratified by maximum.

One new odd maximum M gives the block matrix

\[
 F_M=\begin{pmatrix} F_{\mathrm{old}} & v \\ u^t & 0 \end{pmatrix}.
\]

As a formal power series,

    det(I-zF_M)=det(I-zF_old)(1-rho_M(z)),
    rho_M(z)=z^2 u^t(I-zF_old)^(-1)v.

The scalar rho_M is zero if the path from M exits or is trapped below M before returning, and otherwise is the monomial z^r for its first-return length. Determinism makes this a single term. In a genuine nonterminal cycle the maximum satisfies M=5 mod 12: its predecessor below M must have exponent one, hence M=2 mod 3, while T(M)<M requires exponent at least two, hence M=1 mod 4. Proving rho_M=0 for all such M remains equivalent to cycle exclusion. At M=3053 the 46-step boundary walk exits at 3077; its near return supplies no contradiction.

## Controls

The identities for production five and minus three are respectively T(16n+3)=T(n) and T(4n-1)=T(n). Their literal quotient retains both three-cycles (13,33,83), (17,43,27) and the minus cycles with maxima 7,91. The threshold-ten control has the exceptional edge 103->31; it must not identify 413 with 103 because their carriers are 155 and 31. Its nine-cycle with maximum 161 survives. The scalar return factors are respectively 1-z^3, 1-z^3, 1-z^2, 1-z^7 and 1-z^9. The quotient and determinant identities therefore provide no separator themselves.
