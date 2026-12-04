---
name: theory/models_computation/L8432_cyclic_mean_integrality/_proof
desc: "Affine induction, a denominator intersection, and the first wrong parity prove original-offset integer closure."
tags: []
sources: []
created: 2026-10-28T08:23:24Z
updated: 2026-10-28T08:23:24Z
---

# theory/models_computation/L8432_cyclic_mean_integrality/_proof

For a binary word W of length n with k odd letters, let c_W be its
integer carry, so its formal branch map is

    F_W(x) = (3^k x + q c_W)/2^n.

At a segment entrance the output is the weighted mean of the actual
source rows. All segment maps have the same slope, and their constants
satisfy the assumed carry identity. Applying the maps therefore sends
that entrance mean to the same weighted mean of the exit rows. Induction
over the supplied segments proves the mean identity at every boundary.
After r source windings each input returns, so F_output(y)=y, and the
output has total type (rN,rK).

Set D=2^(rN)-3^(rK). Both Ly and Dy=q*c_output are integers. Therefore
the denominator of y in lowest terms divides gcd(L,D). This proves
the precise denominator assertion and gives y in Z when the gcd is one.
The source is positive and q>0, so K>=1 and its fixed-point equation
has positive carry. Hence D>0, D is odd, and 3 does not divide D.
Every L supported on 2 and 3 is consequently paid.

It remains to check the physical branch choices. For any odd q, an
integer entrance and an integer formal endpoint force every intervening
branch to have its native parity. Otherwise the first incorrect choice
sends an integer to a rational of 2-adic valuation -1. At every later
step, multiplication by the odd number 3 and addition of an integer
cannot cancel a negative valuation; division by 2 lowers it again.
The endpoint could not be an integer. Apply this observation to the
complete closed output word. Every phase is now an ordinary integer.
Positivity follows throughout from the positive entrance and positive-q
formal maps. The offset is unchanged in every displayed map.

The determinant guard is not dispensable. At q=11 the actual cycle
with phase sequence (8,4,2,1,7,16) has word 000110. Combine this track
with the preceding phase, using weights 3:2. Common letters followed
by 110/011 ->101 give the closed formal output word 000101 at 56/5:

    (56/5,28/5,14/5,7/5,38/5,19/5).

Its maximum is smaller than 16, but it is not an ordinary integer
output. Here L=5 and the source determinant is 2^6-3^2=55.
Clearing the denominator changes the original offset and does not
repair this missing hypothesis.
