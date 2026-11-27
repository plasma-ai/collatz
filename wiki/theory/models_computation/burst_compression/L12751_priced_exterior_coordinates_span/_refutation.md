---
name: theory/models_computation/burst_compression/L12751_priced_exterior_coordinates_span/_refutation
title: "Exterior spanning counterexample"
desc: "One eligible coordinate form cannot span a nine-dimensional exterior dual."
tags: []
sources: []
created: 2026-10-30T06:30:00Z
updated: 2026-10-30T06:30:00Z
---

# Exterior spanning counterexample

***

Apply this to the interior kernel, N=2n-1 and r=n-1, with weight 9^-w_k.
A nonzero I-coordinate gives the weighted wedge bound

    |coordinate_I| >= d_I 9^(-sum_(k in I) w_k),
    d_I=I(A_J)/I(A).

To infer a product of sup norms one must also divide by a Hadamard factor,
for example (n-2)^((n-2)/2); this factor was deliberately omitted in the
optimistic spanning test below. The test is therefore easier to pass than a
sufficient G4 certificate. Its failure is still decisive for this proposed
certificate, while its success alone would not prove G4.

The minimum over individual coordinate bounds is much too small: the
retained n=32 random fixture gives a coordinate price below -41503 bits,
versus the desired -4096 bits. This is NOT a short lattice vector or a
counterexample to G4. The coordinate lower bound simply does not prove G4.

Repair tested: retain only coordinates with

    g d_I 9^(-sum_I w_k) >= 2^(-4n^2),

and ask if their restrictions span the r-dimensional dual of wedge^(r-1)
Lambda. A spanning set would control every nonzero wedge, after retaining
its Hadamard factor. Complete enumeration at n=10, local mask 237124727,
refutes even the optimistic spanning claim:

* all 75582 sets I of size 8 among columns 1,...,19 were checked;
* g=1 and every complementary submatrix has full row rank;
* exactly ONE set passes the optimistic price test:
  I=(1,2,3,4,5,17,18,19), sum_I w_k=173;
* its complete index ratio is
  3390177395195569758611762998753252001452130304;
* its price is approximately -397.1489002 bits, and its restriction has rank
  one, whereas the necessary spanning rank is nine.

All price decisions used integer comparisons, not the displayed logarithms.
Because there is only one eligible form, the rank-one failure is exact over
Q, not an inference from a deficient modular rank. With the Hadamard factor,
even this one coordinate fails the sufficient -400-bit bound. Tests at n=6,8
had optimistic ranks 5/5 and 7/7, so stopping there would have missed the
obstruction. The full-word convention is epsilon_(6n+1+j)=bit_j(mask),
0<=j<3n-1, and every other prefix bit zero through index 9n+1.

Standing: (P1) proved; the universal coordinate-spanning supplier is FALSE
with the explicit n=10 counterexample; G4 itself remains OPEN. A repair using
linear combinations of exterior forms must price their complete integral
lifts and dual norm. The coordinate census gives no such bound.
