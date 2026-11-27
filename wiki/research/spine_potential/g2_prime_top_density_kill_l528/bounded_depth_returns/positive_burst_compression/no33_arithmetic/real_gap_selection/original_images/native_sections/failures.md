---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/native_sections/failures
title: "Exact failures and surviving repairs"
desc: "Counterexamples to selected charts, automatic acquisition and degree-only prices leave the full useful-original supplier open."
tags: []
sources: []
created: "2026-10-30T11:40:00Z"
updated: 2026-10-30T14:06:55Z
---

# Exact failures and surviving repairs

***

All words below are formal binary words. They refute only the statements
specified here, not L528 or an ordinary-source acquisition theorem whose
hypotheses they have not been shown to satisfy.

## Selected minors and specialization

At n3 and local mask2, deletion columns 2,4,6 form

    [[81,64,294912],[1,1,5832],[64,81,531441]],

whose determinant is -327879. The same minor for the zero word has
determinant 712385. A fixed real sign, hence the proposed total positivity
of this chart, is false. The full rectangular matrix still has rank n.

In the symbolic reversed-row chart the same one-bit example is

    [[1,T^2,T^6],[1,1,T^3],[T^2,1,T]].

Its determinant is -T(T-1)^2(T+1)(T^4-T-1). The last factor is coprime
to product_(j=1)^6(T^j-1). At T=9/8 it has numerator -2143, coprime to
product_(j=1)^6(9^j-8^j). Therefore this local chart cannot be inverted
using only monomials and those cyclotomic factors. This does not refute
a full-image annihilator: this one-bit word satisfies L12764, whose other
columns supply the required inverse section. Complete-module elimination
is the surviving repair; a chart-only elimination is not.

At n4 mask204 the evaluated full and endpoint-deleted matrices have
ranks four and three modulo 5; the complete endpoint ideal is 5. A
rational-polynomial Smith computation cannot discard this vertical
coefficient prime. The two integral polynomial image certificates and
the complete coefficient spaces retain it directly.

The previously refuted narrow endpoint divisor remains false. Exact
deletion quotients at (n,mask)=(3,54),(4,204),(6,21845) are respectively
81,5,712385, which fail to divide the proposed multiples
153,33201,2150849260665. This does not refute a wider quadratic supplier.
L12762 proves its native part with exponent 2n; L12764 proves full
nonnative multiplicity control under its repeated-window hypothesis.

## Word acquisition and relative radius

The repeated-window condition is not universal, even cofinally for one
fixed infinite word. Take the Thue-Morse word epsilon_j=popcount(j) mod 2.
It contains no constant triple: every three consecutive positions include
a full pair (epsilon_(2r),epsilon_(2r+1))=(a,1-a). It contains no alternating
length-six block either. Such a block contains three consecutive aligned
pairs, or the two inner aligned pairs and their forced edge partners;
their preimage would contain a constant triple.

If n identical windows of length n-1 start in 2n consecutive positions,
two starts have distance at most two for n>=3. Their equality gives that
window period one or two. For n>=7 this forces a forbidden constant triple
or alternating length-six block. Thus this one fixed word fails the
condition at every n>=7. A generic supplier for the remaining words, or
an ordinary-source theorem excluding them, is still required. A finite
binary word is not a counterexample ordinary orbit.

The near-right defect has g_0=D_(n-2), g_1=9D_(n-1). Its coordinate-one
projection gives absolute tail covering radius at least theta_1 g_1/2,
already greater than 2^145 at n12. Thus an absolute-radius-below-one
shortcut fails. The relevant ratio is instead
theta_1 g_1/g_0=9zq^(8n)(1-q^(n-1)), which decays. This repairs the
normalization but proves no upper bound for the full relative radius;
L12763 still needs that bound or a direct integral section.

## Row-zero and pin controls

Row-zero native exponents need not be strictly decreasing. At n2 with
epsilon_13=1 and all other bits zero, row zero is
(59049,5832,576,4608,32768), with native valuations (10,6,2,2,0).
L12758 uses a gap between total polynomial degrees, not this false
coordinatewise monotonicity.

At n4 in the zero word the complete row

    (0,-64,173384,-2128761,3810745,1681984,-184041,81,0)

lies in both ker A and ker u, and its complete originals are not both zero.
The denominator-cleared upward shift is

    (0,0,-2448880128,81905214528,-893875258944,
       19754902080,7750582272,-10469888,4096).

It remains in ker A, but its coefficient norm is 46656 times larger.
An upward shift therefore is not a contraction of useful originals.
Dividing only P-pQ by X-z is also not a common-zero contraction: the
unchanged Q remainder leaves the original source relation unclosed.

For n4 with the right-edge bit, full integer kernels of A_orig-pB_orig
at p=129 and -127 contain both nonzero pin-compatible rows and zero-original
rows. Their cancellation depths are at least 12n+3, outside the native
escape criterion. Zero originals cannot be used for the integer
contradiction. Signed cycles use the reflected pin and do not acquire the
eligible positive increasing ramp. Native five keeps all original
denominators and has negative leading credit; algebraic escape alone
does not exclude its dynamics.

## Degree and coefficient height must be controlled together

The expensive n10 fixture's complete weighted-cutoff-one coefficient
space has rank one and primitive log2 F=428.115... . At cutoff two a
native-unit row has log2 F=44.675... . Their exact ratio exceeds 2^300.
This blocks optimizing degree while ignoring coefficient height, not
the joint uniform claim L12767. Complete integer saturation and the full
weighted price survive every retained difficult fixture. The still-missing
input is a uniform estimate, not another numerical census.


[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/native_sections/coefficient_sections|The complete coefficient construction gives the surviving tested repair]]; [[theory/models_computation/burst_compression/L12755_narrow_gaussian_endpoint_divisor/_index|L12755 retains the narrow-divisor refutation]]; [[theory/models_computation/burst_compression/L12751_priced_exterior_coordinates_span/_index|L12751 separately refutes exterior-coordinate spanning]]; [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/native_sections/evidence/_index|the exact checks reconstruct these witnesses]].


## Complete-module geometry

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/native_sections/polynomial_geometry|Integral constant fibres and conditional rational height bounds]] separate algebraic lifting from its price. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/native_sections/relative_initial|Relative native initial forms and signed path matchings]] provide a weaker escape criterion. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/native_sections/fibre_obstructions|Exact prescribed fibres, degree jumps and circuit quotients]] delimit the live complete-module repair. The uniform supplier and unchanged-source admission remain open.
