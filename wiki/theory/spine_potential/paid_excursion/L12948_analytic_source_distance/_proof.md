---
name: theory/spine_potential/paid_excursion/L12948_analytic_source_distance/_proof
title: "L12948: Analytic source cost equals reciprocal distance"
desc: "Analytic source cost equals reciprocal distance."
tags: []
sources: []
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T00:00:00Z
---

# L12948: Analytic source cost equals reciprocal distance

***

## Statement and spaces

Fix r>1/16. Let g be real with sup_n 16^n|g_n| finite, and put
Y_n=16^(-n)(m'+sum_(i<n)16^i g_i), for one real m'. Define

    E_r={y: y_j r^(-j)->0},   ||y||=sup_j |y_j|r^(-j),
    V_h=span{g,Lg,...,L^(h-1)g},
    beta_h=inf{sum_j |a_j|r^j: a has finite support,
               <a,Y>=1, <a,L^i g>=0 for i<h}.

The empty infimum is infinity. Both g and Y belong to E_r. Let M_g be
the closure of the union of V_h. Then beta_h=1/dist(Y,V_h), with 1/0
interpreted as infinity; beta_h increases, and sup beta_h is finite
exactly when Y is outside M_g. Nonrationality of G(z)=sum g_nz^n over R
implies M_g=E_r and beta_h tends to infinity.

## Distance duality and finite support

The dual of E_r is the space with norm sum|a_j|r^j. Every feasible a has
1=<a,Y-v><=||a|| ||Y-v|| for v in V_h. If d=dist(Y,V_h)>0, Hahn--Banach
provides an annihilator of V_h of dual norm one and value d on Y.
Dividing by d attains the bound in the full dual space. Truncate it,
then correct its finitely many constraint defects on a fixed set of
columns where the independent rows Y and a basis of V_h have full rank.
The correction tends to zero. This proves the same infimum over finite
supports. If d=0, finite-dimensional V_h is closed and contains Y, so
there is no feasible vector. Monotonicity and the closure statement follow.

At width K, the same argument gives the reciprocal truncated sup-norm
distance. These distances increase to the full distance: any sequence
of approximating elements of V_h with bounded errors has bounded
coordinates in a fixed basis, by evaluating on independent fixed
columns. A convergent subsequence and coordinatewise passage give a
full-space approximation with the limiting error. Consequently the
finite-width costs decrease to beta_h, including the infinite case.

## Nonrational shift cyclicity

If a dual vector annihilates every L^i g, then F(L)g=0, where
F(z)=sum_j a_jz^j is analytic for |z|<r. On the space
sup_n 16^n|v_n|<infinity the forward shift has norm 1/16. If F is
nonzero, choose s in (1/16,r) avoiding its zero moduli, and factor F=P H
where P collects the finitely many zeros in |z|<s. Both H and 1/H are
analytic near the closed s-disc, so H(L) is invertible and P(L)g=0.
This is a finite recurrence, making G rational over R. For rational g,
finite-column rank descends the recurrence to Q. Thus a nonrational G
has no nonzero dual annihilator, and Hahn--Banach gives M_g=E_r.

## Actual integer sources and the converse boundary

On literal rational data within the stated size class, put
a_j=c_j3^O_j/S, S=sum c_jX_j!=0. The source equation becomes <a,Y>=1
and the rows become <a,L^i g>=0. Rational points are dense in each
finite rational affine feasible set. Conversely, undoing 3^O_j and
clearing denominators produces an integer c with its actual nonzero S.
Thus the real infimum equals the infimum over actual integer relations.
Scaling c does not change a; this is not an unquotiented bijection.

Rational G alone does not imply finite beta_h. The size-class example
g_n=32^(-n), m'=-2 has Y_n=-2g_n and Gamma_n=-2*(1/2)^n tending to zero.
Every annihilator of g kills Y. The m=1 positive cycle is a different
control: its g_n=7/9^(n+1) does not satisfy the present size hypothesis.

If instead h_n=16^n g_n is absolutely summable and Gamma_n tends to
Gamma!=0, rational G has an eventual annihilator with no root 1/16.
A power of L absorbs the finite prefix without introducing that root;
call the resulting annihilator P. Since (16L-1)Y=g,

    P(L)Y_n=C*16^(-n),   C=Gamma P(1/16)!=0.

The limit follows by multiplying by 16^n. The coefficients of P divided
by C supply a finite feasible relation. This is the valid converse.

On a hypothetical positive survivor the divergence conclusion is a
consumer, not a refutation of a universal contradictory upper supplier.
It also does not show every immediate residual lower bound diverges:
an actual-S chain may kill one additional row in advance, leaving that
immediate residual zero while its anticipatory changes still cost money.
Such chains exist on nonrational formal words by finite row independence.
They do not obey the extra restriction S=16^h, and are not asserted to
be ordinary positive survivors. No impossibility of arithmetic estimates
is inferred from this duality.
