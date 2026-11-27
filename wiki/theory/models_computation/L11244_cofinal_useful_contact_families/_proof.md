---
name: theory/models_computation/L11244_cofinal_useful_contact_families/_proof
title: "Proof of the cofinal useful contact family"
desc: "Boundary multiplication, constant-loss contact rank, nilpotent-shift nonvanishing and the fully paid original-source consumer."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# Proof of the cofinal useful contact family

***

Write r=p/q, beta=q/p and R=p-q. A quadratic's norm is the sum of
the absolute values of its coefficients in the unordered monomial basis
Y_iY_j, i<=j. Contact K means that its first K coefficients after
substitution Y_i=phi_i(z)=sum_(m>=0)e_(i+m)z^m vanish. Only the
digits through index D+K-1 enter these equations.

## Boundary multiplication

For the formal image treat F as independent and put
phi_i=z^(-i)(F-sum_(m<i)e_m z^m). Let V_D be the integral image of
the homogeneous quadratics on phi_0,...,phi_D. Put

    v=(1,0,...,0), w=(0,e_0,...,e_(D-1)), B_inf=span_Q(v,w).

Choose t with e_(t-1)=1 and define L_i,L_i^- as in the statement.
The L_i generate the linear ideal of B_inf. The tail recurrence and
the affine source recurrence give, respectively,

    z L_i(phi)=L_i^-(phi),     L_i^-(Y(X))=beta L_i(Y(X)).       (1)

For Q in V_D, multiplication by z remains in the rational image V_D
if and only if its quadratic representative vanishes on B_inf.
Indeed, at z=infinity with F independent,

    phi_0=F, phi_i=z^(-i)F-e_(i-1)/z+O(z^(-2)), i>=1.

Here the O(z^(-2)) term is independent of F; the displayed F term
is retained also when i=1.

The forbidden terms of zQ are F^2 z, the constant F term, and the
F-free z^(-1) term. Their coefficients, up to signs, are exactly the
three coefficients of Q(sv+uw). A formal-zero representative has
these coefficients zero, so the condition is well-defined on V_D.

Conversely, put L_t=0 and use

    Y_iY_j-e_(i-1)e_(j-1)Y_t^2
       =L_iY_j+e_(i-1)Y_t L_j,  i,j>=1.

Together with Y_0L_i this expresses a boundary-vanishing Q as
sum_i L_i M_i, integrally, with sum_i norm1(M_i)<=2 norm1(Q).
Replacing L_i by L_i^- represents zQ integrally with norm at most
4 norm1(Q). Thus q-pz has an integer lift of norm at most
(q+4p)norm1(Q), equal to 1100 norm1(Q) in the native case.
It preserves contact and kills the source polynomial by (1).

Conversely, integral universal-zero division from L11243 gives
W=U/(q-pz) in V_D. Since zW=(qW-U)/p belongs to the rational
image, the necessity argument puts W in this boundary ideal.
The entire once-divided contact family is therefore precisely the
boundary-ideal contact family, with integral representatives.

For comparison, dim_Q V_D=3D and the boundary map has rank three,
witnessed by Y_0^2,Y_0Y_t,Y_t^2. A rational basis of its kernel
can be selected from the short generators L_iY_j, each of norm at
most two. At D=J+1 and contact 2J, a pigeonhole argument gives
a nonzero formal row of norm at most 6J(12J^2+1)^2: use 3J
independent generators and coefficient box [0,H]^(3J), with
H=(12J^2+1)^2. There are more inputs than the at most
(12J^2 H+1)^(2J) contact outputs. This row can vanish at the
actual source. The useful family below addresses that distinct issue.

## Rank after one contact is removed

Now D=J+1 and K=2J-1. Write H_J with rows i=1,...,D as

    (e_(i-1), e_i, ..., e_(i+J-1)).

Subtract e_(i-1) times row t from each other row and expand along
the first column. The remaining J by J matrix B consists exactly
of the first J jets of L_i(phi), i!=t. Therefore

    det B=+/-det H_J.

Over any field where this determinant is nonzero there are linear
combinations U_a, 0<=a<J, with U_a(phi)=z^a+O(z^J).
For 0<=l<=2J-2 the product U_floor(l/2) U_ceil(l/2) has leading
term z^l. These K product jets form a triangular matrix with unit
diagonal. They lie in the span of all P_a=L_iL_j, proving rank C=K.
The rational combinations prove rank only; their integer costs are
not silently discarded.

In particular every prime of the index [Z^K:C Z^N] divides det H_J:
away from those primes the same proof gives full rank over the
residue field. If Delta=abs(det H_J), a more explicit scalar bound
is available. The adjugate of B gives integral T_a with
T_a(phi)=Delta z^a+z^J R_a(z), after a common sign choice.
The balanced products have contact matrix Delta^2 I+Delta N,
where N_(l',l) can be nonzero only when l'>=J+floor(l/2).
Thus N^h=0 for h=ceil(log2(2J)). The finite inverse series shows
that the least scalar delta divides Delta^(h+1). This does not
bound the full coefficient metric at the rate required below.

## The integral family and its common zeros

Choose any integral N by K matrix A and positive scalar delta with
CA=delta I_K. The entire Hermite image gives such a pair. The least
possible scalar is the exponent of Z^K/CZ^N, or largest Smith
invariant; the index need not equal that exponent.

Let S be the lower K by K shift. For each product P_a=L_i L_j,
take Z_a=L_i^- L_j. Their norms are at most four, their jet
matrices are C and SC, and S^K=0. Define

    F_a=delta P_a-sum_b (AC)_(b,a)P_b,
    G_a=delta Z_a-sum_b (ASC)_(b,a)P_b.                    (2)

All contacts below K cancel. These are integer quadratics on the
same D+1 endpoints, all in the boundary ideal, with sufficient payer

    B(C,A,delta)=4[delta+max_a{norm1((AC)_a),norm1((ASC)_a)}]. (3)

On the affine source line set u_a=P_a(Y). If every F_a and G_a
vanishes, put ell^t=u^t A/delta. The F equations give u^t=ell^t C.
Using (1), the G equations then give

    ell^t(beta I-S)C=0.

Full row rank of C and invertibility of beta I-S imply ell=0,
then u=0. Every L_i^2 is among the P_a, so all L_i(Y)=0.
Conversely this makes every F_a and G_a zero. Their common source
zero set is exactly Y(X) in B_inf.

A positive source is outside B_inf. A zero among the first D digits
would force the corresponding positive endpoint Y_i to be zero.
If those digits are all one, boundary membership would force
Y_1=...=Y_D, contrary to strict increase under p>q, R>0.
Here D>=2. Thus some family member is useful at every positive
ordinary source; this does not declare every member useful.

## Cofinal acquisition at one source

An infinite positive integral path cannot have an eventually periodic
binary word. For a period of length a beginning at s, put

    E=p^a-q^a, C_0=R sum_(i<a)p^(a-1-i)q^i e_(s+i),
    W=E y_s+C_0>0.

Repetition would give

    q^(am)(E y_(s+am)+C_0)=p^(am)W.

For q>1 and coprime p,q, this forces arbitrarily high powers of q
to divide the same positive integer W. The native q=128 satisfies
this condition. The finite family itself also allows q=1.

For any fixed prime l, a non-eventually-periodic binary word has
unbounded forward recurrence order over F_l. Otherwise the nested
nonempty affine sets of recurrence coefficients stabilize, giving
a single recurrence on every prefix. Its finite state space makes
its output eventually periodic; injectivity of {0,1} into F_l
transfers that conclusion to the original word.

The recurrence-jump inequality of L11234 uses only field operations.
At a jump to order J+1 it excludes every prefix with order at most
J and length minus order at least J+1. Singularity of H_J would
give a nonzero degree-a polynomial, a<=J, annihilating J+1 shifts.
Its prefix of length J+1+a contradicts that excluded profile. The
argument permits initial zero runs. Hence normal H_J occur cofinally
over F_l. Choosing l=2 gives cofinal odd det H_J, odd integer image
index and odd least scalar. No division by q in F_2 is involved.

## Complete original price and the open metric

Specialize p=243,q=128,R=115, y_0=115t_0-9>=106 and n=36t_0-5.
All prefixes and endpoints come from this unchanged positive integer.
The finite endpoint substitution in L11240 gives q^K dividing Q(y)
for every integral contact-K quadratic. For a useful member define

    P_Q(n)=(36q^D)^2 Q(Y(n)), g_Q=content(P_Q).

Its primitive value is nonzero and has precision at least

    7(K+2D)+4-v2(g_Q)=28J+11-v2(g_Q).

The sufficient strict original-price inequality is

    (y_0+1)^2 r^(2D)norm1(Q) < q^K odd(g_Q)/81,

or, since 2D=K+3,

    81(y_0+1)^2 r^3 norm1(Q) < (q/r)^K odd(g_Q).          (4)

The scalar, all coefficients, the full original denominator and
entire content are retained. These general quadratics do not receive
the cheaper leading-cancelled affine price of L11241.

An upper bound (3)<=C(y_0)2^(epsilon K) with
epsilon<log2(q/r)=7-log2(243/128)=6.075187496... along cofinal
acquired J would contradict (4) for an infinite native path. The
cofinal metric is open. Cofinal rank and positivity alone do not pay
it. The [exact metric tests](metric.md) show why neither free
primitivity nor a blanket content refund supplies the missing bound.
