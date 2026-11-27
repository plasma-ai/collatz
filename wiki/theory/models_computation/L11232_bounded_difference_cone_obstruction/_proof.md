---
name: theory/models_computation/L11232_bounded_difference_cone_obstruction/_proof
title: "Proof of the bounded-difference cone obstruction"
desc: "Unique short base expansions give binary semigroup coefficients, and a symmetric generating polynomial supplies a strictly positive dual for every fixed difference order."
tags: []
sources: []
created: 2026-10-29T05:59:25Z
updated: 2026-10-29T05:59:25Z
---

# Proof of the bounded-difference cone obstruction

***

This is the author-recorded proof of
[[theory/models_computation/L11232_bounded_difference_cone_obstruction/_index|L11232's quantified family]].
Use the parameters d,b,M,a_i,D,K,L,N in that statement.

## Binary word and ordinary positive source

Because sum_(i<d)b^i=(M-1)/(b-1),

    N=3dM+3(M-1)/(b-1)-3d+7 < bM

for d>=2 and b=4d+1. If n=sum k_i a_i<bM, the total k=sum k_i is
less than b and sum k_i b^i<=k b^(d-1)<M. Therefore floor(n/M)=k,
and the base-b digits of the remainder uniquely determine all k_i.
Every e_n is zero or one in the entire declared window.

Put p=243,q=128,R=115. Solve the simultaneous congruences

    y_0=-R sum_(j=0)^(N-1)e_j p^(-j-1)q^j modulo q^N,
    y_0=106 modulo R.

They have a unique residue class modulo Rq^N, since q and R are coprime.
Take its least positive representative. Reduction of the first congruence
modulo each q^i proves inductively that every endpoint of
q y_(i+1)=p y_i+R e_i is integral. Positivity propagates; the second
congruence propagates because p=q modulo R. Modulo q the current y_i
is zero for digit zero and -1 for digit one, so these are actual native
digits. The physical original is the positive integer
n=(36y_0-251)/115=36((y_0+9)/115)-5. All endpoints in this word use this
same original.

## Exact dual

Let E(X)=1/product_i(1-X^a_i), whose coefficients count those
representations, and put

    Z_0(X)=product_i(1+X+...+X^(a_i-1)),
    Z(X)=(X-1)Z_0(X)=sum_(j=0)^(K-1)z_j X^j.

The polynomial Z_0 is symmetric of degree D-d=K-2, and
Z_0(X)E(X)=1/(1-X)^d. Hence for every i>=0,

    sum_(j=0)^(K-2)[X^j]Z_0 E_(i+j)
      =[X^(i+K-2)] Z_0 E = binomial(i+D-1,d-1).

Taking a forward difference and using sum z_j=Z(1)=0 gives

    w_i=sum_(j<K)z_j h_(i+j)=2 binomial(i+D-1,d-2).

For all i used below, i+j<N, so the unrestricted representation
counts in this identity are precisely the binary digits already proved.
Successive forward differences satisfy

    Delta^r w_i=2 binomial(i+D-1,d-2-r)>0, 0<=r<=m.

Suppose W=sum_(r=0)^m (X-1)^r P_r is a nonzero polynomial of degree at
most L+1 with each P_r coefficientwise nonnegative. A highest-degree
term from any nonzero summand has positive coefficient. Thus no such
leading terms cancel; each monomial X^i(X-1)^r actually used has
i+r<=L+1. Pairing the K centered residuals of W with z gives

    sum_(r=0)^m sum_i [X^i]P_r Delta^r w_i > 0.

If every residual vanished the same pairing would be zero. This is the
required contradiction. The argument excludes a nonnegative cone, without
excluding any row outside that cone or any construction using more than
the fixed orders specified.
