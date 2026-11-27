---
name: theory/models_computation/fixed_source_rigidity/L11287_unit_contact_conductor/_proof
title: "L11287: proof"
desc: "A saturated rank-two contact lattice has an odd quotient determinant, supplying nonzero primitive source values with growing exact valuation."
tags: []
sources: []
created: 2026-10-29T07:00:00Z
updated: 2026-10-29T07:00:00Z
---

# L11287: proof

***

Fix one integral binary path q y_(j+1)=p y_j+c e_j, with p>q,
c=p-q, q=2^t for an integer t>=1, and p,c odd. Fix a shift s.
Write the shifted digits again as e_j and the shifted source as y_s.
For d>=1 put m=2d, beta=q/p, E_m=sum_(j<m)e_j X^j and

    L_d = {(A,P) in Z[X]^2 : deg A,deg P<=d,
                              A E_m-P=0 mod X^m},
    H_d^e = (e_(i+j+1))_(0<=i,j<d),  D_d=det H_d^e.

Assume D_d!=0. The coefficients a_0,...,a_d of A obey d-1 equations

    sum_(i=0)^d a_i e_(k-i)=0, d+1<=k<=2d-1,          (T)

and P is their convolution through degree d. The rows in (T) have full
rank d-1: after adding the convolution row k=d, the columns 0,...,d-1
give the nonsingular H_d^e with reversed column order. Thus L_d is a
saturated rank-two integer lattice. Saturated means that an integral
vector whose integer multiple lies in the lattice already lies in it;
all defining equations are homogeneous integral equations.

Let R_i=(A_i,P_i), i=1,2, be any Z-basis of L_d. Then

    A_1 P_2-A_2 P_1 = kappa X^(2d),                    (J1)
    |kappa| = |D_d|/g_T,

where g_T is the gcd of the maximal minors of (T), with g_T=1 for d=1.
In particular kappa is a nonzero integer. To verify the second identity,
take a unimodular HNF transformation of the transpose of (T). Its last
two rows are a saturated kernel basis and its nonzero block has
determinant of absolute value g_T. Append the two linear functionals
a_d and P_d. The resulting square determinant is plus or minus D_d,
by expansion along the a_d row. In the transformed basis it is plus or
minus g_T times the determinant of these two functionals on the kernel.
That last determinant is kappa, the coefficient of X^(2d) in (J1).
The order m and degree at most m of the left side prove the full
polynomial identity (J1), not just its leading coefficient.

Define the fully denominator-cleared affine image of a pair by

    alpha(R)=p^(d+1) A(beta),
    eta(R)=c p^d P(beta),
    alpha(R)y_s+eta(R)=q^m k(R).                        (J2)

All three quantities alpha, eta and k are integers. For k, unroll the
same actual prefix:

    p y_s+c E_m(beta)=p beta^m y_(s+m).

The contact equation then puts the value in q^m Z[1/p], while the degree
bound makes it an integer. Coprimality of p and q finishes the divisibility.
No endpoint has been replaced by a unit.

Evaluation of (J1) proves

    det[(alpha_i,eta_i)] = p c kappa q^m,
    det[(alpha_i,k_i)]   = p c kappa.                  (J3)

Consequently the image in (alpha,eta) has index |kappa| in the full
source-compatible lattice

    {(p u,c v) : u,v in Z, p u y_s+c v=0 mod q^m}.

That lattice has covolume p c q^m, because c is invertible modulo q^m.
This is an exact image-index statement, not a bound on a polynomial lift.

## Cofinal unit orders and the original source

If D_d is odd, (J1) makes g_T and kappa odd. Therefore the map

    L_d/2 L_d -> F_2^2,  R -> (alpha(R),k(R)) mod 2   (J4)

is an isomorphism by (J3). For any integer basis R_1,R_2, exactly one
of R_1, R_2, R_1+R_2 has alpha odd and k odd. This pair is primitive
as an integer coefficient vector: if a common integer divided it, its
quotient would still be in the saturated lattice, contradicting the
coprime basis coordinates. Its affine image has odd gcd, because alpha
is odd. Its value is nonzero and has exact valuation m*v2(q), even after
division by the complete affine gcd.

Such odd orders are cofinal separately for every fixed shift of a
hypothetical infinite positive ordinary binary source. The digits cannot
be eventually periodic, by the unchanged-integer divisibility argument
given below. Hence their series over F_2 is nonrational:
a rational binary series has a finite recurrence-state space and an
eventually periodic tail. Its tail starting at e_(s+1) is nonrational too.
The last-normal-order argument over F_2 given below gives unbounded d
with det(e_(s+i+j+1)) odd. This use of ordinary integrality is essential;
an arbitrary 2-adic point with a periodic code need not be excluded.

Now retain the full original chart and prefix bank:

    y_0=(a N+b)/h,  C_s=q^s y_s-p^s y_0,
    a_o=alpha p^s a,
    b_o=alpha(p^s b+h C_s)+eta q^s h.                 (J5)

For the three native charts, a=1,115,139 is odd, respectively;
(b,h)=(5,2),(251,36),(2363,128). Then a_o is odd, its full content
g_o=gcd(a_o,b_o) is odd, and

    a_o N+b_o=h q^(s+m) k,
    v2((a_o N+b_o)/g_o)=(s+m)v2(q)+v2(h).             (J6)

The valuation grows with d. In particular neither a zero value nor
collapse of conductor remains an obstruction for these selected forms.
All shifts use the one original N, the complete C_s, and the actual
native chart. This proves cofinal existence for each fixed s, not one
uniform cutoff in s and not bounded gaps between selected d.

The paid polynomial bound at the shifted source is

    B_s(R)=p^d[p y_s H_beta(A)+c H_beta(P)],
    H_beta(F)=sum_i |F_i| beta^i.

For these positive charts and a positive original N, the complete
coefficientwise pullback price is exactly

    B_original(R)=h q^s B_s(R)/g_o.                  (J7)

Indeed the coefficient multiplying the absolute A coefficients before
division by g_o is

    p^s |aN|+|p^s b+h C_s| = h q^s y_s.

Here aN,b and C_s are nonnegative; positivity of C_s follows from the
whole positive carry bank. The complete B coefficients contribute
h q^s c p^d H_beta(P). This equality prevents losing the prefix price
or adding a fictitious fresh source credit.

## Nonperiodicity and the normal-order lemma

If two tails of one integer path have identical digits at positions a<b,
their length-k bank difference gives q^k | y_b-y_a for every k. This
forces equality of these two ordinary integers. For a positive binary
path, y_(j+1)-y_j=c(y_j+e_j)/q>0, a contradiction. An eventually
periodic word would have two such equal tails.

Over any field, a nonrational series sum a_j X^j has unbounded nonzero
leading Hankel determinants det(a_(i+j)). To see this, a first nonzero
coefficient a_t gives a nonzero order-(t+1) anti-triangular determinant.
If r were the last nonzero order, solve its recurrence

    a_(k+r)=sum_(i<r)t_i a_(k+i), 0<=k<r,

and denote the residual at later k by b_k. If b_j is the first nonzero
residual, j>=r, eliminate columns ell=j,...,r of the order-(j+1)
Hankel matrix, in descending order, by subtracting the same recurrence
combination of earlier columns. Its upper right block is zero. In the
bottom right block the entries before the anti-diagonal vanish and
the anti-diagonal entries equal b_j. Thus its determinant is
plus or minus Delta_r*b_j^(j-r+1), nonzero, a contradiction. With no
later residual the series is rational, again a contradiction.

Apply this to each tail of the binary digit series over F_2. A rational
series over this finite field has finitely many recurrence states and
an eventually periodic tail. Nonperiodicity therefore gives cofinal
odd digit Hankel determinants. Since q is even and p,c are odd, the
recurrence also gives y_j=e_j mod 2, so the state determinants at the
same orders are odd. No assertion about adjacent normal orders or
their gap sizes follows.

The positive 3/2 ceiling source supplies a control with cofinal units
and the entire conductor. Its full price stays above the divisibility
floor. Signed fixed points 0,-1 have eventually constant digits, so
they do not satisfy the cofinality hypothesis.
