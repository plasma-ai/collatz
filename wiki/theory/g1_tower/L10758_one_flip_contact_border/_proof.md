---
name: theory/g1_tower/L10758_one_flip_contact_border/_proof
desc: Trace-pairing arguments prove both bordered row rank and the excluded low-grade columns.
tags: []
sources: []
created: 2026-10-29T00:20:00Z
updated: 2026-10-29T00:20:00Z
---

# theory/g1_tower/L10758_one_flip_contact_border/_proof

***

## Contact and the complete border

Write epsilon=1-2u with u binary. An integer contact vector has
sum q_j=2tau and Uq=tau, where U has rows i=n,...,T-1 and entries
u_(i-j). Thus its kernel is represented integrally by

    B=[U,-1; 1^t,-2] on (q,tau).

Put S=(QG-R)/X^T. Its constant ell equals sum_(j=1..n)q_j epsilon_(T-j).
Consequently ell=-q_0+2m, where

    m=tau-sum_(j=1..n)q_j u_(T-j),  psi=(q_0,m).

Append q_0 and m to B and work modulo two. Eliminate q_0 using its
appended row. The other rows have indices i=n,...,T, columns
j=1,...,n and tau, followed by the all-one q row. If a row relation
has coefficients a_i and lambda, put beta=sum a_i alpha^i. Its jth
equation is

    1_(b+1<=j<=c+1) a_(j+c)+Tr(beta alpha^(-j))+lambda=0.  (1)

For j=1,...,b the partial identity is absent. Since b>=r+1, r
successive differences give Tr(beta(1+alpha^(-1))alpha^(-j))=0
for j=1,...,r. These powers are a field basis; the trace pairing
is nondegenerate and alpha!=1. Hence beta=lambda=0. The remaining
pivot columns in (1) give every a_i=0. The tau-column was not needed.

The bordered matrix and B therefore have full row rank modulo two.
Reduction of ker_(Z_2) B surjects onto the binary kernel, and the two
appended rows map it onto F_2^2. Lifting gives psi(K tensor Z_2)=Z_2^2.
The original rational contact rows are independent: each is the
all-one row of B minus twice its corresponding U row. Thus their
rank is T-n and the kernel rank is 2n+1-T=2b+2.

More generally, if A has rank rho, K=ker_Z A, and appending a
two-coordinate map phi raises the rank by two, then

    [Z^2:phi(K)]=d_(rho+2)([A;phi])/d_rho(A),             (2)

where d_i denotes the complete positive gcd of i-square minors.
Smith reduction of A proves this: a nonzero maximal bordered minor
must use its rho nonzero Smith columns, leaving a two-minor of the
map on the kernel columns. Here phi=(q_0,ell), so the index has
two-valuation one. Formula (2) uses full minors, including prime powers.

## Excluded low grade

Suppose a rational nonzero contact pair has grade h<=c-r-1. Its
integral coefficient equations again have the matrix B, now with
j=0,...,h. A nonzero rational kernel would give a primitive integer
kernel vector, so it suffices to show full column rank modulo two.
Put beta=sum_(j=0..h)q_j alpha^(-j). At rows i=h,...,c-1 the flip
is absent and Tr(beta alpha^i)=tau. There are at least r+1 consecutive
rows. Differences give beta=0 and tau=0. At rows i=c,...,c+h the
flip then gives q_(i-c)=0. All these rows are inside the contact range.
The binary kernel is zero, proving the lower bound c-r.

## Primitive cross and its root

For two pairs, with residuals S_0,S_1,

    Q_0R_1-Q_1R_0=X^T(Q_1S_0-Q_0S_1).                 (3)

Its constant residual is -2 det[(q_00,m_0),(q_10,m_1)]. In fact
the entire cross is even. Modulo two, G=(1+X^T)/(1+X) and Q is
divisible by 1+X. Writing Q=(1+X)Q' gives R=S=Q', so (3) vanishes
modulo two. An odd psi determinant therefore makes the complete
cross content have two-valuation exactly one. After dividing it
and X^T, the primitive residual P has odd constant. At v2(w)>0
every other nonzero term has larger valuation, and P(w)!=0.

The argument is independent of the affine multiplier and offset.
It transports to both offset signs and multiplier5. It asserts no
parity distribution among the short vectors of K.

## A false rectangular substitute

Full row rank of E+VW does not imply nonsingularity of I+WE^+V
for a chosen right inverse of a rectangular E. Over F_2 take
E=[1,0], V=[1], W=[1,1], E^+=[1,0]^t. Then E+VW=[0,1] has full
row rank, while I+WE^+V=0. The unused columns cannot be omitted;
equation (1) retains them. This failure concerns a proposed proof
device, not the border-rank statement.
