---
name: theory/g1_tower/L10551_proportional_gap_quotient_output_bounds/_proof
desc: "Output bounds use the original quotient without an integral lifting penalty."
tags: []
sources: []
created: 2026-10-28T22:35:00Z
updated: 2026-10-28T22:35:00Z
---

# theory/g1_tower/L10551_proportional_gap_quotient_output_bounds/_proof

***

Let an integral input y represent u. It supplies integer output coefficients
and the common dyadic precision of the compatible original bank. Let y0 be
the minimum real preimage of u in the weighted Euclidean norm. The complete
real source kernel kills A,B0,B1 and C, so y and y0 have the SAME affine
output. Estimate that output with y0 using the source coefficient bound:

    ||P_u||_1 <= 800k 2^Xmin ||y0||_W
               =800k 2^Xmin ||u||_Q.

No nonintegral input is evaluated dyadically. Integrality and precision came
from y, whereas the norm is a bound on the invariant output itself. The
integer lifting lemma remains necessary for statements about bounded inputs.

For each window delta and both theta sources, write z=delta/h and
c=18/5. The first possible ordinary remainder term is the exact least term
of L3693 times a product of factors 1-(z_s/z_v)q^(k-K), with k=m+h+1.
All k-K are positive. At every embedding |q|=2^(13/10)/a<1, so the
products and subsequent geometric tail have a uniform bound. Thus

    log2|sigma(R_s,delta)|
      <= X_delta-(alpha-13/10)((c^2+2c-1)/2-z^2)h^2+O_a(h).

Since |z|<=1/6+O(1/h), the uniform coefficient is8597/900. Fixed-field
multiplication and projection cost constants; summing the windows costs a
polynomial factor. Descent holds on the actual six-coordinate support in
every completion, giving the stated bound for l_E on the original quotient.

For the content assertion put I_A=sum O A_delta. The exact inclusion
I_A subset a^K0 O implies a^K0 divides every l_A value. Conversely
n_A belongs to I_A and is a rational scalar, hence belongs to K5. An
integral input realizing A=n_A therefore descends and has l_A=n_A.
Consequently a^K0 divides g_h divides n_A. The upper asymptotic is exactly
the conditional estimate for n_A in L10542; the lower divisibility is
unconditional. K0=(32/25)h^2+O(h).

For the raw output HNF <(g_h,b),(0,s)> at common precision K_h,
2^K_h divides s, so its index in the precision lattice is
 g_h s/2^K_h>=g_h. This is not a subquadratic raw index. Dividing only
l_A by g_h changes the bank variable; it is not common-content removal.

The output and remainder estimates do not force directional escape of a
short source vector. That is the open supplier in the research argument.
