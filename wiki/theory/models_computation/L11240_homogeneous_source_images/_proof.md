---
name: theory/models_computation/L11240_homogeneous_source_images/_proof
title: "Proof of full homogeneous source-polynomial image"
desc: "Transversality gives two independent linear source coordinates; products retain their full image and jet interpolation gives the contact rank."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# Proof of full homogeneous source-polynomial image

***

Put D=J+1 and K=dJ. All coefficients below order K use only the
specified D+K letters. Write Y_i(X)=a_i X+c_i, with a_i=(p/q)^i,
and V_m=(e_m,...,e_(D+m))^t. Let

    W=span_Q(V_0,...,V_(J-1)),  U=span_Q(a,c).

We first prove Q^(J+2)=W direct-sum U. Suppose

    A c+B a=Z(S)e,  deg Z<=J-1,

on the J+2 displayed positions. Applying qS-p on positions 0,...,J
gives

    ((qT-p)Z(T)-AR)(S)e=0.

The polynomial has degree at most J. Invertibility of H_J forces it
to be zero. As qT-p is nonconstant and R is nonzero, comparison of
degrees implies Z=0 and A=0; the original equality then gives B=0.
The first J columns of H_J are independent, so dim W=J, dim U=2,
and the direct-sum assertion follows.

The linear forms vanishing on W are exactly the linear contacts of
order at least J. Restriction to U is an isomorphism from this
two-dimensional space to U's dual. Thus there are rational linear
forms L_0,L_1 of contact J whose source restrictions are respectively
1 and X. The homogeneous products

    L_0^(d-k) L_1^k,  0<=k<=d,

have contact at least dJ and restrict to 1,X,...,X^d. This proves
surjectivity, including all polynomial coefficients and evaluation at
any prescribed rational source.

To compute the contact rank, invert H_J to obtain rational linear
combinations f_0,...,f_J of phi_0,...,phi_J whose first J+1 jets
are respectively 1,z,...,z^J. Each f_j has order exactly j. Every
integer m between 0 and dJ is a sum of d integers from 0,...,J.
The corresponding product has order exactly m. In particular the
first dJ coefficient rows have rank dJ. Since source restriction on
their kernel is surjective of rank d+1, adjoining the source rows
increases the rank by d+1. This proves joint independence.

## Sharpness of the contact cap

For the periodic word (0^J 1), H_J is the antidiagonal permutation
matrix and

    phi_i=z^(J-i)/(1-z^(J+1))  (0<=i<=J),
    phi_(J+1)=phi_0.

Every degree-d homogeneous evaluation has numerator degree at most dJ
over the common denominator (1-z^(J+1))^d. Contact dJ+1 therefore
forces its whole formal evaluation to vanish.

Specialize p=243,q=128,R=p-q and put u=q/p. The vector
Y_i(X_*)=-(R/p)phi_i(u) satisfies the source recurrence with

    X_*=-q^J/(p^J+p^(J-1)q+...+q^J).

Consequently every source-polynomial image of a contact-dJ+1 form
vanishes at X_*. It cannot contain the constant polynomial 1. The
source X_* is negative and nonintegral. The example refutes a stronger
uniform finite-rank assertion; it is not a positive ordinary infinite
path.

## Complete native contact and primitive price

For a positive ordinary prefix

    128 y_(i+1)=243 y_i+115 e_i,  e_i in {0,1},

the finite identity through every endpoint i+K is

    y_i=-(115/243) sum_(k<K)e_(i+k)(128/243)^k
        +(128/243)^K y_(i+K).

An integral homogeneous Q of contact K therefore has 128^K dividing
Q(y_0,...,y_D). Indeed substitute the finite identity, use homogeneity
for the common factor -115/243, and use the vanishing of every formal
coefficient below K. All remaining rational denominators are odd.
The evaluated quantity is an ordinary integer, so its 2-adic
valuation yields the asserted integer divisibility. No endpoint is
assumed to be a unit.

For the native original n=36t_0-5 and y_0=115t_0-9 define

    C_i=115 sum_(k<i)128^k 243^(i-1-k)e_k,
    Z_i(n)=128^(D-i)[243^i(115n+251)+36 C_i].

Then Z_i(n)=36*128^D*y_i. If P_Q(n)=Q(Z_0(n),...,Z_D(n)) is a
nonzero polynomial and g is its full positive coefficient content,
the primitive P_*=P_Q/g obeys

    v2(P_*(n)) >= 7K+d(2+7D)-v2(g),
    |P_*(n)| <= (36*128^D)^d/g * (y_0+1)^d H_r(Q),
    H_r(Q)=sum_I |Q_I| r^(sum I),  r=243/128.

The size bound uses y_i+1<=r^i(y_0+1). At a zero evaluation the
valuation assertion means divisibility; usefulness is a separate
nonzero condition. A sufficient strict size inequality for a useful
primitive value is

    (y_0+1)^d H_r(Q) < 128^K odd(g)/9^d.

The rank theorem supplies neither this inequality nor a uniform bound
for the integral source-image index. These remain explicit inputs to
the proposed arithmetic application.
