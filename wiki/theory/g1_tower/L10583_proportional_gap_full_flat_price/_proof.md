---
name: theory/g1_tower/L10583_proportional_gap_full_flat_price/_proof
desc: "A complete primitive flat lattice certifies finite bounds for every nonzero constant class and an original-source witness."
tags: []
sources: []
created: '2026-10-29T00:00:00Z'
updated: 2026-10-30T00:18:45Z
---

# theory/g1_tower/L10583_proportional_gap_full_flat_price/_proof

***

The retained matrix P has 103 integer rows and 1280 coefficient columns,
representing 80 degree-at-most-15 coordinate polynomials. Every row is
substituted into all five formal equations and its scalar coefficients
1 through 35 are checked as zero. Seven integer coordinate minors have
determinants with gcd one. Their determinants are recomputed, so P is
independent and its row lattice is primitive at every prime.

The complete descent-plus-jet coefficient matrix has rank at least 1177
over the rationals, certified by a rank 1177 minor modulo 1000000007.
The 103 exact independent kernel vectors give the matching upper bound.
Primitivity therefore proves that P generates the FULL integer flat
kernel, rather than a search sublattice. Its scalar constants are all
nonzero and have gcd 10*3^18. No minimum constant class is fixed.

Let G=PP^T. At 4096-bit Arb precision, all diagonal entries of G^-1
are rigorously enclosed strictly between 0 and 2^-338. They are the
squared norms of a dual basis. If a nonzero lattice vector had norm
at most 2^169, every pairing with that dual basis would be an integer
of absolute value less than 1, hence zero, a contradiction. Thus every
nonzero vector, in every constant class, has norm greater than 2^169.
The exact inequalities G_ii<2^368 also give lambda_last<2^184.

The best one-norm row of the retained basis has

    C=7729210011012374046268122563020737941411186459865060,
    H=5552780652500850915158600148493398017161135114301572588 < 2^182.

Its exact scalar polynomial has degree 231, gap 36, and the sum of
absolute tail coefficients is less than |C|. Multiply both scalar
values at u=1 by the ENTIRE normalizer 2*3^508. Both are integers.
Dividing their gcd gives an opposite-sign pair of bit-height 974.
Evaluation at the original dyadic bank to 4096 bits gives valuation 813,
strictly below the retained precision, so it is determined exactly.
Its margin is -161. The opposite signs imply a nonzero value at every
positive integer; the negative margin proves no exclusion.

For the degree 15 scalar-image boundary, work first inside this complete
gap 36 lattice. Its scalar polynomial image has exact rank 97: a modular
minor certifies the lower rank, and a rational solve gives six independent
scalar-null vectors whose complete coefficient outputs vanish. The
additional jets 36..131 have rank 96, which rises to 97 on adding the
constant. Jets 36..132 already have rank 97. Thus gap 132 permits a
nonzero constant and gap 133, and every larger gap, do not. The full
degree 15 scalar-image rank is129: the initial 32 jets have rank 32 in
the full 135-dimensional source kernel, and the residual image has rank 97.
The source rank is checked by matching its 1145 nonzero coefficient rows
with a modular rank 1145 certificate. No modular deficiency is promoted
to a rational upper rank.

The witness matrix was constructed by completing the degree 15 source
kernel, reducing its five-dimensional quotient, imposing all gap jets,
and reducing the dual metric before recovering the primal basis. The
checker replays none of that discovery and assumes no LLL optimality:
it checks the exact defining equations, full rational rank, all-prime
primitivity, original metric and full scalar price from the retained
inputs. The coordinate-minor certificate and compressed integer matrix
are required mathematical assets, not cached success output.

An exact quotient reduction avoids interpreting large stored lifts as
an intrinsic price. For independent old rows A and complement rows E,
put X=EA^T(AA^T)^(-1) and Q=EE^T-XAE^T. If an integer unimodular
matrix T reduces a common integer multiple of Q, replace the complement
by E'=TE-round(TX)A. This is a unimodular block change of the full
integer row lattice. Its projected Gram matrix is TQT^T, and rounding
adds at most (1/2)sum_i ||A_i|| to each lift. No rational normalization
of the scalar constant is performed.

All bounds have this precise finite domain. The separate
[[theory/g1_tower/L10586_proportional_gap_minimum_class_lift/_index|minimum-class lift]]
prices the specific minimum positive constant. Neither result proves
a uniform basis theorem or identifies a real theta value with the
fixed positive integer bank.
