---
name: theory/models_computation/fixed_source_rigidity/L11283_cofinal_useful_module_pairs/_proof
title: "L11283: proof"
desc: "Author proof of cofinal balanced useful pairs at one hypothetical binary source."
tags: []
sources: []
created: 2026-10-29T04:26:09Z
updated: 2026-10-29T04:26:09Z
---

# L11283: proof

***

Write beta=q/p. Unrolling the recurrence at length M gives

    p y0+c E_M(beta)=p beta^M y_M.                         (1)

Every endpoint belongs to the same integral path. The full source-zero
module has the basis

    U=(c,c E_M-p y_M X^M), V=(0,(pX-q)X^M).              (2)

Indeed write P=A E_M+X^M B. Its source condition is equivalent, by (1),
to p y_M A(beta)+c B(beta)=0. Subtract (A/c)U. The remaining second
component is X^M[B+(p y_M/c)A], whose bracket is divisible by pX-q in
Q[X]. This proves generation and independence; the determinant is
c X^M(pX-q). No endpoint is made a unit.

Order module terms by degree, then column 0<1. When the two basis rows
have the same leading column, cancel the larger leading term by a
polynomial multiple of the other row. Only row additions are used. The
sum of their leading-term positions strictly decreases, so reduction
terminates with distinct leading columns. The determinant is unchanged.
If their pivot degrees are delta0,delta1, the leading determinant term
cannot cancel: the nonpivot entry of the row with leading column 0 has
strictly smaller degree. Thus delta0+delta1=M+1.

For the resulting rows (A1,P1),(A2,P2), set

    W=A1 P2-A2 P1=c X^M(pX-q),
    C=A2 A1'-A1 A2', D=A2 P1'-A1 P2'.

Differentiate A_i E_M-P_i=0 mod X^M and subtract after multiplying by
the other A_i. The E_M' terms cancel, so C E_M-D=0 mod X^(M-1).
Substituting the two source-zero equations into W'(beta) gives

    G(C,D):=p y0 C(beta)+cD(beta)=-c W'(beta)
           =-c^2 p beta^M != 0.                         (3)

Reduce this pair by the same basis, repeatedly cancelling the largest
term in a pivot column whose degree is at least that column's pivot
degree. All new terms are smaller, so this also terminates. The remainder
in component j has degree below delta_j. Subtracted module elements
have source value zero and precision M, hence preserve (3) and precision
M-1. This is a rational degree reduction, not free integer height.

Clear every coefficient denominator by D0>0, and divide the resulting
integer pair by its complete gcd g>0. The primitive pair is t times the
rational remainder, t=D0/g. With d its maximum degree,

    G=-t c^2 p beta^M,
    Z=p^d G=-t c^2 q^M p^(d+1-M).                       (4)

The integer coefficients and deg(A),deg(P)<=d make Z an integer. By
(1) and the approximation congruence, G belongs to q^(M-1) Z[1/p].
Because p and q are coprime, q^(M-1) divides Z in Z. The triangle
inequality gives B>=|Z|, where B is the stated full bill. Dividing (4)
by q^(M-1) gives the positive integer

    h=t c^2 q p^(d+1-M),
    t>=p^(M-d-1)/(c^2 q).                              (5)

This factor cannot be discarded. In a homogeneous native ratio a common
scalar may cancel, so (5) is not an additional charge to count twice.

It remains to prove cofinal balanced degrees for the hypothetical path.
Define S(X)=sum_(j>=0)y_(j+1) X^j. Then

    (q-pX)S=p y0+c E(X).                               (6)

If S were rational, E would be rational, hence would satisfy an eventual
linear recurrence over Q. Its finite binary alphabet makes its recurrence
states finite and its next letter determined; its tail would be periodic.
If the digits from j0 and j0+h agree forever, subtraction of the full
N-step banks gives q^N | y_(j0+h)-y_j0 for every N. These are fixed
integers, hence equal. This contradicts strict increase of the positive
path. Therefore S is not rational.

For completeness, a rational coefficient sequence a_j with nonrational
series has unbounded nonzero leading Hankel determinants Delta_n.
Otherwise take the largest r with Delta_r!=0. For this path a0=y1>0
ensures such an r exists. Solve

    a_(k+r)=sum_(i<r)t_i a_(k+i), 0<=k<r,

and define its residual b_k for all k. If b_j is the first nonzero
residual, then j>=r. In the Hankel matrix of order j+1, for columns
ell=j,...,r in descending order subtract sum_(i<r)t_i times column
ell-r+i. The upper right block is zero and the lower right block is
(b_(r+u+v))_(0<=u,v<=j-r), zero before its anti-diagonal and equal to
b_j on that anti-diagonal. Thus

    Delta_(j+1)=plus or minus Delta_r b_j^(j-r+1)!=0,

a contradiction. Hence all residuals vanish and the series is rational,
also a contradiction. This proves unbounded normal orders of S.

At such an order n set M=2n-1. Suppose a nonzero pair in V_M had degree
<=n-1. The source condition makes

    Q=(p y0 A+cP)/(pX-q)

a polynomial of degree <=n-2. Equation (6) and the approximation condition
give A S+Q=0 mod X^(2n-1). The coefficients at n-1,...,2n-2 give an
n by n homogeneous system for A's coefficients. Reversing their order
gives exactly H_n, so A=0, then Q=P=0, a contradiction. Every nonzero
module row therefore has degree at least n. The two pivot degrees sum
to 2n, so both equal n. The reduced differential has d<=n-1 and precision
2n-2, and (3)--(5) give all remaining assertions.

The proof gives neither an upper bound for t and the primitive coefficients
nor effective spacing of the normal orders. For the 3/2 binary ceiling
map positive integer paths exist, and the construction applies with its
entire bill >=q^(2n-2); balance and nonvanishing alone exclude nothing.
