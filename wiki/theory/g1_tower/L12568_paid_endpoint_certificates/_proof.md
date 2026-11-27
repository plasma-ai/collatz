---
name: theory/g1_tower/L12568_paid_endpoint_certificates/_proof
desc: |
  Exact native seeds, full jet corrections, whole-lattice duals and complete dyadic endpoint checks on a declared finite domain.
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T21:08:21Z
---

# theory/g1_tower/L12568_paid_endpoint_certificates/_proof

***

Put rho=2/3, gamma=2-log2(3). Native integral forms have
 deg P0<=m-1, deg P1,P2<=m-2 and contact at least 2m-2+s.
All weighted norms sum EVERY |P_(j,a)|rho^a. Point image means
Phi_m=3^(m-1)(P0(rho),P1(rho),P2(rho)); source value means
I_A=3^(m-1)A(rho,-C). Full coefficient content and point-image content
are distinct.

**Dependency roles.**
[[theory/g1_tower/L12560_quadratic_point_selection/_index|L12560 supplies the nonsquare-discriminant source guard]].
[[theory/g1_tower/L12565_affine_correction_price/_index|L12565 supplies the entire correction-fiber and translated dual inequalities, and the surplus price formula]].
[[theory/g1_tower/L12566_dyadic_source_endpoint_branch/_index|L12566 supplies the explicit dyadic branch being tested]].

The proof of each finite assertion is exact reconstruction of its retained
input followed by the obligations below. Search scripts, floating objectives,
reduced-basis quality and search completeness are not premises. The source
lists and every required vector are in `evidence/assets/`; the deterministic
replay is `evidence/main.py`. No cofinal conclusion follows from these data.

## Entire sources and selected seeds

The half-clock source has R_j=j(j+3)/2, E_j=1+floor(R_j/2), E_-1=0,
and c_(R_j)=2^E_j-2^E_(j-1). The four-block source has the same R_j
and c_(R_j)=15*16^j. Both include all complete even blocks and have
C=null: no ordinary integer realizing the infinite word is supplied.
The unit source uses the one 327-bit positive integer C in
`assets/unit_scalar.json`, independently iterated from x0=C-1.
The x27 control similarly uses C=28. The nonliteral control has C=3,
y0=-3, c_k=1 for odd y_k and 2 otherwise, y_(k+1)=3(y_k-c_k)/2.
It is distinct from the native cycle c_k=2^k.

For every source the retained seeds have (m,s)=(33,10),(43,13),(56,13).
The half-clock, x27 and nonliteral seeds lie in normalized point class
2^(-m)Phi_m=(4,2,2) modulo five. The four-block seeds instead use
(1,0,1) modulo seven. Both discriminants are nonsquares at the specified
prime. The unit source uses only the scalar class 2^(-m)I_A=1 modulo
three, which is sufficient for that fixed source. All forms are integral;
no rational lift or correction cost is omitted.

| source | log2 norm at 33, approximately | at 43 | at 56 |
| --- | ---: | ---: | ---: |
| half-clock | 11.675045 | 14.052760 | 12.011028 |
| four-block | 24.598062 | 25.720415 | 24.523206 |
| fixed unit, scalar class | 0.037983 | -0.035258 | -2.129427 |
| x27 | 38.643656 | 53.972059 | 103.492848 |
| nonliteral C=3 | 22.892865 | 28.843862 | 35.098793 |

The exact rational norms, separate unweighted norms, full contents and
source integers are retained, not these rounded displays. In particular
the nonliteral seed at 56 has content two; it is kept intact in its stated
affine class. The half-clock and unit seeds have content one. The source
values of the unit seeds have valuations 84,112,134, respectively.
The full x27 and unit coefficient prefixes are reconstructed by ordinary
iteration of the SAME positive integer at all three orders.

For every adjacent pair the complete correction is

    Q43=A43-z^10 A33,       Q56=A56-z^13 A43.

The replay verifies every normal contact equation, every fresh surplus jet,
the unchanged or prescribed character, and the full correction norm.
For half-clock the correction log2 norms are approximately 14.051510 and
12.023422; for four-block they are 25.721383 and 24.522416. These are
constructed upper prices, not minima.

## The four-block repair and full affine lower bounds

`assets/repairs.json` retains an additional same-class seed at (56,10)
of log2 norm approximately 22.439306, with complete correction log2 norm
approximately 22.467124. It also retains an adaptive primitive-image
prime-seven witness at (56,13), of log2 norm approximately 23.905392;
its entire coefficient content and image-content division are kept separate.

Each `assets/dual_four_block_<s>.json`, s=10,13, contains a complete
integral surplus-lattice basis, an ambient rational weighted dual, its
integer character vector, target phase and one upper seed. The replay
constructs the contact kernel with unimodular HNF and proves equality of
its integral row lattice to the stored basis, then checks every exact dual
pairing on that basis. Native columns include the entire constant head.
It verifies the same seed against its class and all surplus equations.

| surplus | lambda modulo seven | log2 seed lower, approx. | seed upper | correction lower | correction upper |
| --- | --- | ---: | ---: | ---: | ---: |
| 10 | (4,2,6) | 17.776550 | 22.439306 | 17.631086 | 22.467124 |
| 13 | (3,6,1) | 19.928996 | 24.523206 | 20.011248 | 24.522416 |

In both cases the correction uses R=z^13 A43,13. Its phase is computed
from the full rational pairing with R; R is not presumed to satisfy the
new surplus equations. The whole fresh-jet correction is verified again.
L12565 then proves the lower bound for every member of that exact affine
fiber. These lower bounds do not reach the base-order allowance
(4/3)^55, so they do not prove a minimum-price obstruction there.

For 0<=t<=s, complete transport is checked at EVERY normal order m+t.
The exact margin ratio is (4/3)^(m-1)*2^t/||A||_w. The four-block
surplus-13 seed at 56 is affordable from t=2, giving 58 through 69;
the surplus-10 seed gives 56 through 66; the seed at 43 gives 52
through 56. This proves continuous finite affordable coverage 52--69
in one unchanged formal source and character. Half-clock and unit-source
seeds transport their stated classes through 69 as well.

At normal order 69, the logarithmic margins are approximately 23.816035
for half-clock, 11.303857 for four-block, 37.956489 for the unit scalar
class, -67.665785 for x27, and 0.728270 for nonliteral C=3. The fixed
source cost max(1,C^2) must still be paid. It exceeds the positive margin
in the unit and nonliteral controls. There is no contradiction.

## Dyadic columns and complete endpoint identities

`assets/dyadic_branch.json` contains 18 inputs: each of unit, x27,
nonliteral, half-clock and four-block at m=33,43,56, and each of the
native, signed and quinary cycles at m=33. The first three use fixed C.
For the two formal words the positive finite realizers are explicitly
allowed to CHANGE with m, and are used only to test the finite equations.
The checker computes their entire literal precision and verifies the
ordinary positive prefix by direct iteration.

The cycle controls are F=1/(1-2z), C=3; F=1/(1-2z^2), C=-9;
and F=7z^2/(1-8z^2), rho=2/5, C=4. At every input the replay builds
all tau coordinates and integral lifts from L12566, checks each native
column, the exact source-dependent norm, both full endpoint identities,
all constant-block telescopings and every invoked dyadic cutoff. The
native terminal tail is exactly 1/2. The squared norms and coefficients
are exact; diagnostic logarithms carry no proof obligation.

## Finite part of the all-order row bound

The checker constructs the complete half-clock prefix through 7999 and
both powers F,F^2. For every 1<=r<4096 it computes M_j(r) using all
retained nonzero coefficients k>r. It also finds a candidate below 8000,
so no later coefficient can improve the minimum. Among rows with
f_(j,r) nonzero modulo three the exact maximum ratios are
2^93/3^54 at r=54 for j=1 and 2^11/3^5 at r=5 for j=2.
The analytic passage from this finite check to all r is separate, in
[[theory/g1_tower/L12567_single_row_endpoint_limit/_index|the single-row endpoint theorem]].
The coefficient envelope and formal-H1 assertions are not inferred from
finite samples.

The ordinary first-row identity is checked at all available complete
blocks of the retained unit prefix and of the x27 prefix through odd
index 179. The replay retains the complete positive odd cofactor u and
checks 2^(b+E)/3^r=(C+F_<=r(rho))/u exactly.

## Planted runs and scope countermodels

`assets/profiles.json` contains the four half-clock modifications at
m=33, a=16 and b in {23,29,34,48}. Convert the full deposits to even
block lengths, zero those strictly between a and b, set the endpoint
block lengths to at least one, and reconstruct ALL deposits cumulatively.
Each finite modification admits a formal-H1, finite-mass continuation.
For each stored basis, the checker proves equality to the entire integral
normal lattice; it also checks the selected nonsquare-discriminant form.
Where a rational unit dual is present, pairing one on the final basis
vector and zero on the others proves a lower bound for the last weighted
successive minimum by l1/linfinity duality.

For b=48 this lower bound has log2 approximately 8.154947, whereas the
explicit positive-source guard has norm

    14661269979136/1853020188851841

and primitive point image (-180666505,43046721,0). At X=-C with C>0
its value is strictly negative. Its log2 norm is approximately -6.981725.
A long whole-lattice direction therefore coexists with cheap selected
escape. No claim of an optimal basis or selected minimum is made.

`assets/scope_countermodels.json` retains the period-0111 prefix and
normal linear form (1-2z^3)X-1. It has norm 70/27, minimal clearing
factor 27, source value -27-11C and contact 64 at m=33. The entire
literal precision is 86 and the least positive C is replayed exactly.
These data support
[[theory/g1_tower/L12569_normal_certificate_information_ceiling/_index|the refutation of the certificate information ceiling]].
For comparison, the complete constant-prefix and native-cycle normal
lattices at m=33 are also reconstructed and their common source roots
verified. A finite universal-root obstruction is not a cofinal no-go result.

All assertions on this page are finite author-recorded certificates, or
applications of the explicitly linked algebraic results. Delta(M)=9(M-7)/4096,
signed source roots, the negative quinary margin, actual-source factors,
squared indices and weighted/unweighted distinctions remain unchanged.
