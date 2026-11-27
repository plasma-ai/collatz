---
name: theory/g1_tower/L12563_selected_regeneration_certificates/_proof
desc: |
  Whole-lattice dual counterexamples, fully paid positive identities, discriminant guards and one coherent affine regeneration with exact local evidence.
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T18:50:29Z
---

# theory/g1_tower/L12563_selected_regeneration_certificates/_proof

***

## Conventions and complete inputs

Put rho=2/3, d=m-1 and N=2m-2. All forms are integral
A=P0+P1 X+P2 X^2 with deg P0<=d, deg P1,P2<=m-2.
The norm is the COMPLETE sum sum_(j,a)|P_(j,a)|rho^a.
Phi_m=3^d(P0(rho),P1(rho),P2(rho)). Exact rational prices and
every coefficient are retained in evidence/assets. Decimal logarithms
below are approximate displays only. No floating value decides a check.

The two-deposit prefix has c23=8191,c38=4186112 and zeros at every
other index below 145. The three-deposit prefix has c6=7,c18=1016,
c29=64512 and zeros elsewhere below 115. Initial-even versions
are F'=1+2F, including c0=1. Extend each prefix by a complete half-clock
tail starting at its endpoint, with its existing even-clock multiplier.
Every character precision is at most the omitted tail's valuation.
These are compatible formal H1 words, not integer orbits.

The full half-clock word has R_j=j(j+3)/2, E_j=1+floor(R_j/2),
E_-1=0, c_(R_j)=2^E_j-2^E_(j-1). The four-even-block word has
c_(R_j)=15*16^j. All other coefficients vanish. The unit source is
the ONE fixed positive integer exit in the unit record of sources.json,
C=exit+1; every letter of its complete blocks is replayed. It is
the same integer at m=33 and 43. The x27 source replays x0=27,C=28.
The nonliteral C=3 source has y0=-3, c_k=1 for odd y_k and 2 for
even y_k, y_(k+1)=3(y_k-c_k)/2. It is a scope control, not a literal
H1 counterexample. These formulas reconstruct every complete prefix;
a dyadic congruence alone is not used to identify an input.

## Whole integral lattices and rational duals

Eliminate P0 by the low contact equations. Rows m,...,N-1
constrain the 2m-2 integer P1,P2 coefficients. If H=U M^t
is row Hermite form with det U=+-1, the rows of U corresponding
to zero rows of H give the ENTIRE integer kernel. The checker
verifies that equation and unimodularity, completes P0, and compares
row HNF with each retained basis.

In the integer embedding B=3^d W Lambda, W multiplies position a
by rho^a. A unit dual eta pairs with one basis row as one and
all others as zero. Every spanning family contains a vector of
weighted l2 norm at least 1/||eta||_2, also a lower bound for the
last weighted l1 successive minimum. Appending that unit coordinate
to the three-column Phi matrix increases rank in each example.
Thus eta lies outside the entire linear span of original-point
evaluations, allowing all evaluation values.

A first-character dual pairs with each basis row as chi/2 modulo Z.
Every first-class vector has pairing of absolute value at least 1/2
and full norm at least 1/(2||eta||_2). The checker recomputes all
rational pairings, both squared norm bounds, and k=min v2(I).

| complete prefix | m | k | later valuation | first-class conclusion |
| --- | ---: | ---: | ---: | --- |
| three deposits | 33 | 73 | 83 | minimum greater than (4/3)^33 |
| initial-even three deposits | 33 | 74 | 84 | minimum greater than (4/3)^33 |
| two deposits | 43 | 84 | 87 | constructed norm rho^38 |
| initial-even two deposits | 43 | 86 | 89 | constructed norm less than 2^-20 |

Both m=33 later escapes have full norm below one. The explicit
untransformed form comes from
[[theory/g1_tower/L12564_positive_quadratic_identity/_index|the three-block identity]].
Its affine repair 2A(z,(X-1)/2) is integral and primitive and pays
exactly twice the full norm. Both m=43 last minima exceed 2^37.
These are pointwise counterexamples, not an obstruction to a
separately formulated cofinal theorem restricted to actual H1.

## Fully paid positive polynomial weights

The preceding single-identity tests retain the complete earlier head in
U, or translate by H and take U to be one deposit. In each case divide
the complete polynomial gcd, recompute the residual against the full F,
and test the exact interval m0<=m<=M-m0+2. If a0 is the first support
position and Mtarget the largest declared target, the full-head grid
uses every support triple at positions at most Mtarget+a0; the translated
grid uses positions at most 2Mtarget+a0. Every triple is reconstructed.

| source and construction | triples | target orders | admissible targets |
| --- | ---: | --- | --- |
| three-deposit, full head | 1 | 25,33,36,43 | 25,33,36 |
| initial-even three-deposit, translated | 4 | 25,33,36,43 | 25,33,36 |
| half-clock, full head | 120 | 16,24,33,43,56 | none |
| unit-reset, full head | 120 | 16,24,33,43,56 | none |
| half-clock, translated | 364 | 16,24,33,43,56 | none |
| unit-reset, translated | 364 | 16,24,33,43,56 | none |
| x27, full head | 1330 | 16,24,33,43 | none |
| x63728127, full head | 2925 | 33,43,56,70 | none |

The unit-reset word has c_(R_j)=2^j. The last row replays the actual
shortcut orbit from x0=63728127 with C=63728128. Every successful
target in the first two rows has exactly one admissible cut. These are
complete failures of the stated finite construction grids, not whole
normal-lattice lower bounds. They motivate polynomial weights.

For a triple a<b<d of support positions, take H=F_<a, U=c_a z^a,
V=sum_(a<k<=b)c_k z^k and W=sum_(b<k<=d)c_k z^k. Use the
translated, complete-gcd normalized identity of L12564 when
0<=W(rho)<2U(rho). On support below 2m+1, sort guarded triples by

    (max(0,N-M)+max(0,m0-m), m0, -M, (a,b,d)),

where M is exact contact and m0 is the minimum native degree order.
Select the first 24, or all if fewer. Every selected generator is
retained and reconstructed. For weights of degree at most D write
w_i=t_i+(3z-2)R_i, deg R_i<D. Include every excess degree and
all N contact coefficients. Eliminate the free R_i rationally to
obtain Q t=0. A retained y with every component of yQ strictly
positive excludes t>=0,t!=0 in this entire specified submodel.

On half-clock and x27 at m=33, D=0,1,2 have exact separators.
At D=4 both have exact positive weights and integral outputs, with
full log2 norms approximately 269.45 and 308.68, upper bounds only.
A second construction starts with integral output and certifies a
rational positive representation. Its three D=8 log2 norms are
approximately 5.83185 (half-clock 33), 5.74917 (half-clock 43),
and 22.97708 (x27 33). Every polynomial weight and every H,H^2
term is expanded. The common scalar denominator D0 is recorded;
the complete cleared output has coefficient content exactly D0.
No correction or expensive coefficient is omitted.

A basis search need not find these witnesses. A D=12 search miss
cannot exclude a D=8 witness, since the former space contains the latter.

## Nonsquare discriminants and captured short balls

The sufficient guard is
[[theory/g1_tower/L12560_quadratic_point_selection/_index|quadratic point selection]].
At m=33,43 each selected output is primitive, normal, has its exact
full norm and source jet, and has nonsquare discriminant after the
recorded complete point-image content division. This numerical
division does not reduce the polynomial norm.

| source | m=33 prime | m=33 log2 norm, approx. | m=43 prime | m=43 log2 norm, approx. |
| --- | ---: | ---: | ---: | ---: |
| half-clock | 5 | 4.91249 | 7 | 4.47091 |
| fixed unit source | 7 | -3.67725 | 11 | -5.81164 |
| x27 | 11 | 22.09227 | 5 | 32.12971 |
| nonliteral C=3 | 11 | 11.54062 | 13 | 15.75558 |
| four-even-block | 7 | 16.10060 | 7 | 16.55396 |

For x27 and nonliteral C=3, the exact entire-image valuation k gives
||A||_w>=2^k/(3^d C^2) for every escaping form: the source integer
is nonzero, divisible by 2^k, and bounded by 3^d C^2||A||_w.
This floor exceeds (3/2)^(m/2), so the ENTIRE open norm ball of
that radius is captured. The short basis images modulo 5,7,11
have rank two and common root -C. Half-clock and the unit source
have rank-three short images at these tested primes. All projective
planes over p=3,5,7,11 are enumerated to check the non-tangent
criterion; its general proof is L12560, not this finite check.

The four-even-block raw prime-five class is absent on the whole
lattice. Its prime-seven outputs exhibit a repair: the m=43 output
is below (4/3)^43 and the m=33 output is above (4/3)^33.

## One coherent affine regeneration

For each (m,s), reconstruct the ENTIRE lattice with native caps
and all contact rows through 2m-3+s. The specified class is

    2^(-m)Phi_m(A)=(4,2,2) modulo 5.

Its discriminant is 2 modulo 5. Every affine output has complete
coefficient content one. At half-clock m=43 the output is
2B0+B1-B4 in the retained basis sorted by exact full norm; the
first five basis rows suffice.

| source | m | s | seed log2 norm, approx. | endpoint log2 norm, approx. |
| --- | ---: | ---: | ---: | ---: |
| half-clock | 33 | 10 | 11.67505 | 5.82542 |
| half-clock | 43 | 13 | 14.05276 | 6.44825 |
| x27 | 33 | 10 | 38.64366 | 32.79403 |
| x27 | 43 | 13 | 53.97206 | 46.36755 |
| nonliteral C=3 | 33 | 10 | 22.89286 | 17.04324 |

Both half-clock seeds lie below (4/3)^m by exact rational comparison.
[[theory/g1_tower/L12561_contact_surplus_transport/_index|Surplus transport]]
gives the same affine class at every order 33 through 56, overlapping
at 43. This is one formal word, not changing finite integer realizers.

Unconstrained seeds also test (33,4),(33,10) for half-clock, x27
and nonliteral3, and (43,13) for half-clock and x27. Their exact
contacts are 68,74,97, respectively. Each fails normal contact at
the first order beyond its transport interval. A replacement seed
must pay its new contact and correction costs.

## Rational controls and limits

At m=8 the entire normal image vanishes for native
F=1/(1-2z),C=3; signed F=1/(1-2z^2),C=-9; and quinary
F=7z^2/(1-8z^2),rho=2/5,C=4. Clearing the squared denominator
gives degree at most m+1 in the native case and m+3 in the other
two. Contact forces capture for all m>=4 and m>=6, respectively.
Their discriminants are rational squares. The native positive-weight
model at m=8,D=8, with all 15 eligible triples, has an exact
separator. The signed C is outside the positive-source sign hypothesis.

Delta(M)=9(M-7)/4096 is unchanged. The inequalities 27<32<125
and 5>4 retain the negative quinary closing margin. These finite
constructions are map-independent. A cofinal theorem must use
actual H1 of ONE positive integer and its original source at every
order. The fixed raw-prime obstruction has only
[[theory/g1_tower/L12562_fixed_prime_literal_obstruction/_index|formal-word scope]].
No proof or refutation of L527 is supplied.
