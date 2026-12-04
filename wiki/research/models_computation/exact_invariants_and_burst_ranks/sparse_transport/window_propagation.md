---
name: research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/window_propagation
title: "Window propagation and the cost of escaping a source line"
desc: "Signed propagation, finite-height stopping, primitive carry bounds, rational rank and gluing retain the open binary selector and full positive residual."
tags: []
sources: []
created: "2026-10-27T00:00:00Z"
updated: "2026-10-27T00:00:00Z"
---

# Window propagation and the cost of escaping a source line

***

The target is convergence of every positive integer through exact positive
transport. The full positive residual estimate is open. The construction here
addresses a restricted binary pair grammar on one unchanged original n,
R=n+1, companion m=(3n+11)/4 and source mass 4/R^2. The held lemmas are
author-recorded at tier 0; no all-height selector is supplied.

[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/arithmetic_transport|The transport sketch supplies the full-source comparison and its residual consumer]].
[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/affine_quotient_selection|The affine quotient sketch supplies saturated deflation and separates quotient distance from lift cost]].

## The construction and the missing implication

Write A=3^40, B=2^63, M=A-B, d=3^19, c0=8d+2^33,
rho=A/B and Y_i=M y_i+c0. Actual binary pair boundaries satisfy

    B Y_(i+1)=A Y_i+Md epsilon_i, epsilon_i in {0,1},
    Y_i+d<=rho^i(Y0+d),  Y0+d<7MR.

For an integer vector c with N coefficients, degree bound D=N-1 and
norm H, let K(N,w,t) impose the w exact equations
sum c_m epsilon_(t+j+m)=0. Its evaluated form Z_t=sum c_m Y_(t+m)
then has B^w divisibility. The source-paid consumer is

    63w-D log2(rho)-log2 H > log2(Y_t+d),

provided Z_t is nonzero. Native residue and finite carry detectors supply
nonvanishing for selected forms, with additional precision when established.

L8080 supplies a polynomial-norm relation after deflating every factor that
has zero affine image. With

    U=sum c_m A^m B^(D-m),
    V=sum c_m sum_(j<m) A^(m-1-j)B^(D-m+j)epsilon_(t+j),
    B^D Z_t=U Y_t+Md V,

actual zero at t>=1 is the different condition
Phi(c)=(U,V)=k(M,-Y_t/d), k nonzero. The active gap is quantitative
escape from this line on unbounded widths of ONE actual source.
Two independent affordable affine images would suffice, but qualitative
rank two of the whole lattice does not give two short image directions.

## What signed propagation supplies

[[theory/models_computation/sparse_transport/L8082_signed_window_propagation/_index|L8082 proves propagation of a zero form when each signed coefficient mass is less than B]].
The recurrence B Z_(j+1)=A Z_j+Md b_j then forces b_j=0 at every
available shift. Its rational digit recurrence cannot have m(D)=D(D+3)/2
actual binary outputs: binary closure would make a nonpositive rational
particular solution contradict the positive source. H<B is sufficient,
but is not asserted to be a sharp threshold.

Equal-cardinality subset collisions give an explicit finite-height bound.
For even n, k=n/2<B and

    (binom(n,k)-1)B^(n-1)>k A^(n-1)(Y0+d),

fewer than (n-1)(n+2)/2 successful pairs occur. Choosing n through 2B-2
gives a quadratic-logarithmic bound below a fixed source ceiling whose
leading log2 term is about 1.10957*10^19. The exact ceiling and the
comparison Y0+d<7MR are in L8082. Sources above it retain their complete
positive atoms. This bound is not an asymptotic all-height estimate.

Without the signed bound, Z0=0 need not propagate to zero digit
convolutions. The positive binary control A=3,B=2,Md=1,
epsilon_j=Y_j mod 2, Y0=1 has c=(2,-1), Z0=0 and b0=2. It is a
different-ratio arithmetic control, not a native counterexample.

## Primitive carries and block repairs

[[theory/models_computation/sparse_transport/L8083_primitive_zero_carry_cost/_index|L8083 bounds every primitive source-line form and identifies bounded carries with the already removable affine origin]].
Every such form has H>=M(Y_t/d)/(A^D-B^D). On the four complete native
fixtures, even the weakest available bound exceeds B^2. Thus searching
below B^2 there cannot test the nonzero source line. Retained primitive
forms above that band leave the carry box |k|<=H/M on the same finite
paths. A box exit has no proved conversion to an affordable new detector.

Forward B divisibility and backward 3^21 divisibility concern different
boundary integers. For the native Thue--Morse prefix at t=1,
c=(-A,A+B,-B) gives b_previous=-A and b_current=-B. The second is
not divisible by B*3^21. This witness has Phi=0; it refutes the automatic
product inference, not every two-place primitive-form argument.

[[theory/models_computation/sparse_transport/L8084_repeated_window_source_budget/_index|L8084 pays equal digit windows from the unchanged source height]].
If length-w windows repeat at i<j, then B^w divides Y_j-Y_i>0 and
B^(w+j)<A^j(Y0+d). An infinite native path therefore needs at least
(63/log2 rho)w-O_source(1) distinct length-w words. In particular at
most 158 aligned block types cannot persist at arbitrarily large scales.
Two-block regrouping has a larger conditional carry modulus when its
first differing digit is early, but that low-complexity class already
has repeated-window detectors. The full dictionary contains two blocks
whose translation difference is Md B^(L-1), restoring a nonzero carry
at coefficient mass B. Blocking alone gives no growing general threshold.

## Rational saturation and the paid-height obstruction

[[theory/models_computation/sparse_transport/L8085_rational_affine_rank_bound/_index|L8085 gives a quadratic source-dependent bound for rational affine-rank deficiency]].
With h_w=(w+1)w^ceil(w/2), a rank-deficient prefix of N augmented
width-w windows satisfies, if N>=w(w+3)/2,

    B^N<=2 A^w h_w(A Y_t+Md w).

The binary recurrence proof uses a rational generating function and its
real sign. It does not replace modular primitivity. The eleven cyclic
width-ten windows of 10011010000, augmented by one, have determinant
-89, and 89 divides M. Their rational rank is full but their rank
modulo 89 is not. This witness still has a cofactor relation with sum
-89, so the complete modulo-M detector is not refuted.

The generic cofactor norm has a w log w exponent, while the rational
position bound is quadratic in w. Neither pays the required linear
arithmetic gain at unbounded widths. A universal linear binary-closure
test is also false: the sum of two periodic indicator sequences of
coprime periods p,q obeys a norm-four degree-(p+q) recurrence, yet its
first pq-1 outputs are binary before the first value two.

[[theory/models_computation/sparse_transport/L8086_paid_primitive_height_obstruction/_index|L8086 rules out making the primitive lower bound detect merely by moving to a larger source height]].
The sufficient nonvanishing condition Y_t>dH(A^D-B^D)/M and the
consumer H rho^D(Y_t+d)<B^w are incompatible whenever w>=40,D>=w.
The degree/contact pairs from polynomial deflation have D>=w. This
obstructs those two sufficient tests together, not other detectors,
extra valuations or different degree/contact tradeoffs.

## Gluing and the next quantitative input

[[theory/models_computation/sparse_transport/L8087_source_line_gluing/_index|L8087 transports the source line exactly and glues two independent zero forms with all coefficient costs retained]].
For nonzero line parameters k_c,k_e, let g=gcd(k_c,k_e). Then

    (k_e/g)c-(k_c/g)e=(BX-A)h,
    h in K(N-1,w+1,t).

If ell is the coefficient gcd of h, its primitive version has norm at most
(|k_e|H_c+|k_c|H_e)/(g M ell). It gains one contact and loses one
degree. Nonvanishing and a sufficient norm-growth rate are both open.

The native first test manufactures two zero forms from three short rows
whose affine images already have rank two. Their full source-line norms
have thousands of bits. Removing coefficient content after gluing leaves
detecting forms of 323,195,66,132 norm bits on the four originals, at
contact nine and degree fourteen. Their original-source margins are all
negative. The apparent removal of source height is exactly a three-row
affine determinant identity: the source factor introduced to manufacture
the zeros cancels. This does not bootstrap short-image rank two from one.

In the same-constant enlarged-alphabet control, the norm-four forms
c=1-X^2-X^3+X^4 and Xc glue back to c, still on the nonzero source
line. The extra contact was already present in the shifted input.
Hence a useful next construction must use different primitive polynomial
relations, retain their reduced multipliers and integer content, and
prove a rate in the case where all affordable images lie on one line.
The first operation is exact and tested; its required uniform rate is
unproved. More finite examples cannot supply that rate.

## Real limits and the global obligation

For W=Y+d and delta=1-epsilon,

    B W_next=A W-Md delta,
    xi=lim W_j/rho^j>=Y0>0,
    W_j-rho^j xi=(Md/A)sum_(r>=0)delta_(j+r)q^r in [0,d].

The actual digit equation gives W_j mod B in {0,d}. Consequently the
fractional parts of (xi/B)rho^j lie in the circular intervals
[0,d/B] and [1-d/B,1), with radius sharpened to qd/B after conditioning
on the current digit. This is a necessary condition only. It supplies no
universal limitation on other window methods and no rational-sum identity
between different completions.

Pair extinction, even at every height, would remove only its internal
surviving diagonal. Full positive exits, repeated re-entry costs
(H_entry/R)^2 and unequal-time mergers retain their separate estimate.
The 3x-1 cycles through 5 and (17,41), the 5x+1 cycles through 13 and
(17,27), and an injective infinite ray retain their respective quadratic
and linear energies. None is assumed to enter the literal native grammar.

[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/window_propagation/_index|The rerunnable evidence retains the original sources, basis certificates, rank controls and primitive gluing vectors]].
