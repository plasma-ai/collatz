---
name: theory/g1_tower/L11751_triple_content_confluent_quotient/_proof
desc: "The complete evaluated triple bounds every confluent denominator and the full norm of a root-removing direct quotient."
tags: []
sources: []
created: 2026-10-29T09:45:00Z
updated: 2026-10-29T09:45:00Z
---

# theory/g1_tower/L11751_triple_content_confluent_quotient/_proof

***

Let G be any integer polynomial of degree at most T-1 whose coefficients
have absolute value at most one, and 1<=h<T. Define K_h as the integer
pairs U=(Q,R) with deg Q<=h, deg R<h and QG-R divisible by X^T.
For coprime positive integers A,B with w=A/B<1/8 put D=BX-A.
The polynomial determinant uses det(U,V)=Q_U R_V-Q_V R_U.
Suppose U,V lie in K_h, U(w) is nonzero, and their nonzero determinant
vanishes to exact order t>=1 at w. Then S=(QG-R)/X^T has degree<h.
The following proof includes the local scalar construction and all its
integrality and norm costs.

## 1. Integer jets from all three components

For U=(Q,R) in K_h put S=(QG-R)/X^T and

    E_h(U)=(B^h Q(w), B^(h-1) S(w), B^(h-1) R(w)),
    g_U=gcd(E_h(U)),  w=A/B,  D=BX-A.

Assume E_h(U) is nonzero and det(U,V) has a root of exact order t>=1
at w. Choose a component of U nonzero at w and invert it modulo D^t.
The resulting unique local scalar quotient P of degree<t satisfies
V-PU=0 modulo D^t. The same quotient relates the residuals S_V,P S_U:
the pairwise crosses of the triples (Q,S,R) are divisible by D^t.
For example Q_U S_V-Q_V S_U=-det(U,V)/X^T, and the other cross follows
from contact. The factor X is a unit at w; no division at X=0 is made.

For the three components, respectively padded to h,h-1,h-1, form INTEGER
jet polynomials

    F_j(Z)=B^(n_j) U_j((A+Z)/B),
    H_j(Z)=B^(n_j) V_j((A+Z)/B),  n_j=(h,h-1,h-1).

Let C(Z)=sum_(i<t) c_i Z^i be their common quotient in Q[Z]/(Z^t).
The constants F_j(0) have gcd g_U. For any prime p choose a component
with v_p(F_j(0))=v_p(g_U)=e. Its integer-coefficient triangular recurrence

    F_j(0)c_i=H_(j,i)-sum_(l=1..i) F_(j,l)c_(i-l)

proves inductively v_p(c_i)>=-(i+1)e. This is valid at primes dividing
A or B as well: these are integer Z-coordinate jets, with no localization
of B omitted. Since the quotient is common to all three components, a
different minimizing component may be used for each prime. Therefore

    g_U^(i+1) c_i is an integer,                    (TC1)
    g_U^t P(X)=g_U^t sum_(i<t)c_i (BX-A)^i is integral.

Writing P=J/H in its complete primitive INTEGER X-coefficient representation,
H>0, gives the divisibility theorem

    H divides g_U^t.                               (TC2)

This uses the whole evaluated triple, not complete coefficient primitivity
of U, a chosen component's value, or a gcd of coefficients in powers of D.
Extra ambient padding increases g_U and weakens the bound; the actual
reduced P,H,J are padding-independent. TC2 is an upper bound, not equality.

## 2. The complete norm, including the residual, and an analytic bound

Use the auxiliary triple Euclidean norm

    N(U)^2=||Q||_2^2+||R||_2^2+||S||_2^2,
    M(U)=max(|Q(w)|,|R(w)|,|S(w)|),  nu=N(U)/M(U).

This does not change the target metric: ||U||_pair<=N(U)
<=sqrt(1+T^2)||U||_pair, since ||S||_2<=T||Q||_2 for a sign source.
It costs only O(log T) logarithmic height. Multiplication by D expands
this triple norm by at least B-A, since all three components multiply by D.
Multiplication by an integer polynomial J has norm at most ||J||_1 N(U).

Choose the component f of U attaining M(U), and the corresponding component
v of V. At complex |z|<=1/4, coefficient Cauchy--Schwarz gives
|v(z)|<(8/7)N(V) and |f'(z)|<2N(U). With

    r=min(1/8,M(U)/(4N(U)))

the circle |z-w|=r lies in |z|<=1/4 and |f(z)|>=M(U)/2. Hence Cauchy's
coefficient estimate for v/f at w proves

    |c_i| <= 3 N(V)/(M(U)(B r)^i).

For L=(A+B)/(B r), this and TC2 yield the complete direct-quotient estimate

    ||J||_1<=H sum_(i<t)|c_i|(A+B)^i
            <=3H N(V) sum_(i<t)L^i/M(U).

Both components of HV-JU are integer polynomials divisible by D^t over
Q[X]. Primitivity of D^t and Gauss's lemma put their quotients in Z[X].
The degree of J is at most t-1, so the quotient pair has grade at most
h-1. Its contact numerator is divisible by X^T because D(0) is nonzero;
the associated residual is (H S_V-J S_U)/D^t. Thus the same division
acts on the entire triple. Apply the norm expansion by D successively t
times, then the triangle inequality and the displayed bound for J, to get

    W=(H V-J U)/D^t in K_(h-1),
    N(W) <= [g_U^t N(V)/(B-A)^t]
             [1+3 nu sum_(i=0..t-1)L^i].            (TC3)

No complete content reduction of W has been used; removing it can only help.
The determinant identity is det(U,W)=H det(U,V)/D^t, nonzero at w.
This is one division by the whole root multiplicity, not a chain of paid jets.

For an easier bound, M(U)<(8/7)N(U), so nu>7/8. Also 8<L<=11nu.
For t>=1, 1+3nu sum L^i <= t(11nu)^t. Consequently

    N(W) <= t [11 g_U nu/(B-A)]^t N(V).              (TC4)

The constant 11 is deliberately inessential. Unlike the strict contraction
test, this bound does not require 11g_U nu<B-A.
