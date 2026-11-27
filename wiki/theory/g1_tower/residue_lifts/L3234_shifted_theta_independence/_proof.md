---
name: theory/g1_tower/residue_lifts/L3234_shifted_theta_independence/_proof
title: "Proof of L3234"
desc: "Complete author-recorded argument for L3234, with its scope limitations."
tags: []
sources: []
created: 2026-10-26T11:02:09Z
updated: 2026-10-26T11:02:09Z
---

# Proof of L3234

***

Clear rational denominators in a putative relation. After comparing the
coefficient of Y^n for sufficiently large n and dividing by X^(n^2), it is
a finite sum of terms

    X^[(r-2j)n+j^2-rj]
        (p_(r,j)(X)+s_(n-j) q_(r,j)(X)),
    s_n=(-1)^tau(n),

where p and q are Laurent polynomials in X^(1/D). Distinct pairs (r,j)
have distinct slopes r-2j; equality between different r's would contradict
their distinct classes modulo 2Z. For large n their finite monomial-support
intervals are disjoint. Each bracket therefore vanishes for every large n.
Both signs s_(n-j) occur arbitrarily late, so p+q=p-q=0. Every coefficient
vanishes; then so does the coefficient of the constant function 1.

Splitting even and odd indices gives, for F equal to Theta or Psi,

    F(X,X^rY)=F(X^4,X^(2r)Y^2)
               +/- X^(r+1)Y F(X^4,X^(2r+4)Y^2).

Relative to the common substitution (X,Y)->(X^4,Y^2), these are shifts
r/2 and r/2+1. At level h the required shifts are

    {r/2^h+2j/2^h : 0<=j<2^h},

which are distinct modulo 2Z. The independence result proves the rank
assertion. Even allowing the unsigned relation
Theta(X,Y)=1+XY Theta(X,X^2Y) does not identify these distinct classes.

**Scope.** The claim concerns rational-linear compression by these natural
shifted functions. It does not rule out a different auxiliary representation,
a nonlinear identity, or a relation between isolated specialized values.
