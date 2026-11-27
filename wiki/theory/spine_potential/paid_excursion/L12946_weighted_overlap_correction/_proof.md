---
name: theory/spine_potential/paid_excursion/L12946_weighted_overlap_correction/_proof
title: "L12946: Proof"
desc: "Complete charge for a source-zero overlapping-row correction."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# L12946: Proof

***

For shortcut T(x)=x/2 at even x and (3x+1)/2 at odd x, fix one
positive integer m. Put X_n=T^(4n)(m), O_n equal to the number of odd steps
before time 4n, p_n=3^(O_(n+1)-O_n), and

    16X_(n+1)=p_n X_n+b_n,  Y_n=X_n/3^O_n,  g_n=b_n/3^O_(n+1).

The full linear carry matrix at height h and width K has raw entries

    Araw_(i,j)=b_(i+j)3^(O_(i+K+1)+O_j-O_(i+j+1)), i<h, j<=K.

Dividing each row by its full nonzero integer gcd gives A(h,K); a zero row
remains zero. These equations are equivalent to sum_j c_j3^O_j g_(i+j)=0.
The original linear value is phi(c)=sum_j c_jX_j, with endpoint X_(h+K).

The coefficient stopping time sigma(m) is the first u>=1 with 3^o_u<2^u.
A positive coefficient survivor means sigma(m)=infinity. Every local word,
state and endpoint below belongs to this same original.

For positive weights w_j, write W=diag(w_j). The lattice argument holds
for any integer row matrix A and integer source row X; the shortcut
specialization is needed only for the final analytic implication.

Fix full original carry rows A at a new width K. Let c kill rows i<h
and have original source X dot c=16^h. Pad c by zero coordinates if needed.
A correction z will give c_new=16c+z of source 16^(h+1).

Let

    L0={z in Z^(K+1): A_i z=0 (i<h), X dot z=0},
    f(z)=A_h z,        t=-16 f(c_h),
    L1=L0 intersect ker f.

Admission means t lies in f(L0). It was checked in each construction; it
cannot be inferred from a real projection. Let W=diag(w_0,...,w_K),
V=span_R(W L0), and

    pi=orthogonal_projection_V(W^(-1) A_h^T),
    ell=|t|/||pi||.

For t!=0 admission gives pi!=0. The real point of minimum Euclidean norm
with f=t in V is t*pi/||pi||^2 and has norm ell. The integer solutions form
an affine translate of W L1. If b_1,...,b_s is any full lattice basis of
W L1, with Gram--Schmidt vectors b_i*, nearest-plane rounding gives an
integer solution z with

    ||Wz||_2^2 <= ell^2 + R^2,
    R^2=(1/4) sum_i ||b_i*||_2^2.

The minimum real point is perpendicular to span(W L1), so the two terms
combine by Pythagoras. The usual reverse-order rounding proof is direct:
each residual coefficient on b_i* lies in [-1/2,1/2]. Consequently

    sum_j |z_j|w_j /16^(h+1)
       <=sqrt(K+1)*sqrt(ell^2+R^2)/16^(h+1).             (WC)

Every source-zero constraint, new row, column weight, and endpoint is in WC.
For t=0 the zero correction suffices. The t!=0 case applies to all tested
source-one steps. This is not a determinant-geometric-mean replacement for
the source-nonzero direction.

If a fixed-source chain satisfies

    sum_(h>=h0) sum_j |z_(h,j)| w_j /16^(h+1) < infinity, (SC)

then c_(h+1)=16c_h+z_h and the triangle inequality give a uniform analytic-cost bound, including the
initial cost. L12945 then excludes the survivor. Summability of the WC right
side is a concrete sufficient supplier for SC. Neither summability nor an
asymptotic bound on its forced term is proved here.

The fixed source value 16^h is an extra arithmetic requirement of this
particular integer recurrence. In general L12945 only requires S_h!=0 and uses
its actual value. One may instead compare c_h/S_h at successive heights;
the differences have original value zero, and summable differences in the
same weighted norm suffice. This general formulation does not assume a
fixed image quotient is admitted at every height. No congruence needed for
an integer correction may be silently dropped in using WC.
For the final implication choose w_j=3^O_j r^j with one fixed r>1/16.
Dividing the recurrence by 16^(h+1) and summing norms gives the bound
||Wc_h||_1/16^h <= ||Wc_(h0)||_1/16^h0 + sum_(k>=h0)||Wz_k||_1/16^(k+1).
This includes the initial vector and every newly added coordinate. The claim
proves the conditional implication and the complete finite charge; it does
not prove admission or summability for all heights.
