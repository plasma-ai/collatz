---
name: research/models_computation/source_arithmetic_tools/mahler/polynomial_pivots
title: "Integral Newton classes and fully refunded polynomial images"
desc: "Exact pivots, integral degree thresholds and the actual character metric separate useful coefficient selection from complete-image source arithmetic."
tags: []
sources: []
created: 2026-10-30T00:00:00Z
updated: 2026-12-09T06:46:49Z
---

# Integral Newton classes and fully refunded polynomial images

***

The target is a useful nonzero affine value at one fixed positive ordinary
original, after every source coefficient, denominator and primitive content
has been charged. The complete quadratic Thue series is the calibration.
The value theorem and its native transfers remain open. The results here
have author standing only, with no independently confirmed weaker keystone.

## Complete argument and the remaining choice

The source, polynomial module M_D and full specialization X are those of
[[research/models_computation/source_arithmetic_tools/mahler/polynomial_selection|the complete coefficient construction]]. Keep both
exponential components and both coordinates of (27U,35U+cV).

1. The [[theory/models_computation/L11207_polynomial_quadratic_kernel/_index|homogeneous coefficient bound]]
   supplies a short polynomial relation. The
   [[theory/models_computation/L11208_polynomial_specialization/_index|integral specialization quotient]]
   removes precisely the zero-evaluation factor, but does not select a
   useful source value.
2. The [[theory/models_computation/L11212_quadratic_newton_pivots/_index|exact Newton-pivot identity]]
   certifies nonvanishing whenever an odd number of free coordinates
   minimize v2(P_m(q0))+E_(J+m). Primitive lambda_n odd is sufficient,
   but no longer the only usable vector predicate.
3. [GAP] The [[theory/models_computation/L11213_newton_useful_selection/_index|uniform useful coefficient supplier]]
   asks for such a vector with coefficient bits at most eta*n^2+C*n,
   eta<9781/3280. Integral solvability, rational degrees and this
   inhomogeneous norm estimate are separate obligations.
4. The [[theory/models_computation/L11209_polynomial_value_consumer/_index|full coefficient-price calculation]]
   still applies: its lower conductor bound holds for every integral
   kernel vector, and the pivot certifies a finite nonzero value.
   Thus step 3 would leave unbounded paid margin and exclude each fixed
   positive original after log2(M+1). This is a conditional implication.
5. Alternatively, the
   [[theory/models_computation/L11214_polynomial_image_odd_saturation/_index|explicit high-degree polynomial image]]
   realizes the entire expected binary source lattice after odd saturation,
   with all selected odd multipliers refunded in their individual pairs.
   [GAP] Its first minimum must still grow, or another source-specific
   useful-pair estimate must replace that supplier.
6. [GAP] Each native application must acquire the source and prove its
   unchanged-original transfer, including every root, connector, reset
   identity and primitive endpoint price. A calibration value theorem
   would not by itself settle those obligations.

The old primitive-odd-coordinate supplier implies the Newton supplier.
Strictness of the existential height assertions is unknown. For individual
vectors the converse fails, but an individual counterexample or an LLL
output is not a separation of those quantified suppliers.

## Integral characters and degree

When epsilon_(J+n+1)=1, P_n(0) odd guarantees a unique Newton pivot.
The character P -> P_n(0) mod 2 may nevertheless be identically zero
on the whole degree-capped integer module. Its exact binary ideal at
(n,d,J)=(4,8,7) has valuation 2,1,1,0,0 at D=8,10,11,12,16,
although the rational evaluated rank is five throughout.

At the five additional complete modules, the full integer ideal is:

| n,d,J,D | gcd of all P_n(0) |
| --- | --- |
| 4,6,9,14 | 3^12 |
| 5,8,13,21 | 2*3^15 |
| 5,8,16,21 | 3^16 |
| 6,9,14,31 | 2*3^19 |
| 6,9,15,31 | 2*3^20 |

The [[theory/models_computation/L11215_polynomial_degree_metric_certificates/_index|exact local elimination certificates]]
give least odd-constant degrees 12,20,34,44,58 at favorable triples
(4,6,9),(5,8,16),(6,9,15),(7,11,18),(8,12,29). The proposed caps
are respectively 14,21,31,42,54. This tests the integral obstruction
directly, instead of inferring it from characteristic-zero degrees.
The rational minimal indices are balanced in all the retained finite
profiles through n=14. No asymptotic balance or norm theorem is inferred.

The explicit (6,9,15,34) representative has 32018 coefficient bits and
primitive precision/height 4954/36647. Its failure is price, not local
solvability. That one witness does not lower-bound the minimum norm.

The parameters d=ceil(25n/16), J=floor(13n/6)+O(1),
D=ceil(19n^2/20) leave the positive conditional budget

```text
233165/2304-(182093/2880)log2(3)>90929/94464.
```

The first favorable shifts admit odd constants at the tested orders
4,5,6,7, but (8,13,17,61) has an even constant ideal. Shifting the last
input to J=29 repairs this finite failure by embedding the certified
(8,12,29,58) module and adding a zero column. Neither eventual bounded
shift feasibility nor an affordable representative follows from these
finite tests. In particular these failures do not refute an asymptotic
supplier or the broader Newton predicate.

## The broader binary flag

For m=n,...,d put

```text
Y_m(P)=6561^D*2^[E_(J+m)-E_(J+n)]*P_m(q0),
F_s={P in M_D:2^s divides every Y_m(P)},
chi_s(P)=sum_m Y_m(P)/2^s mod 2.
```

An odd chi_s implies a Newton certificate at grade s. Conversely every
odd-count pivot is detected at the minimum valuation of its Y coordinates.
Imposing the coordinate parities successively is an exact integral
intersection, not a heuristic reduction modulo an odd prime.

The first grades with nonzero chi_s and their index exponents in M_D
are (0,0),(3,5),(0,0),(3,4),(1,0), respectively, in the five-module
table's order. The retained n=6,J=14 witness has minimum coordinates
{6,7,9}, K=4795 and height 5405. A selected vector may lie in a later
grade: at (5,8,16,21), the first useful grade is zero, but the retained
small-coefficient Newton witness has grade one and minimum at column 7.
The first useful grade is not a claim about every selected vector.

The small index identifies an accessible binary class but supplies no
bound on its shortest useful representative. In particular the homogeneous
relation count cannot be substituted for an inhomogeneous metric estimate.

## The actual coefficient half-character

For the six original M_D(s) modules use exactly eta=X_n/2^s and the
ordinary coefficient Euclidean norm. With an integral row basis B,
G=B B^T and h=eta(B) mod 2, the relevant distance is

```text
epsilon^2=min_(z in Z^rank) (h/2-z)G^(-1)(h/2-z)^T.
```

The retained exact upper representative and odd primal vector prove:

| n,d,J,D | Useful grade s | L | U | Selected K/height |
| --- | --- | --- | --- | --- |
| 4,8,7,8 | 156 | 1149 | 1148 | 2040/3014 |
| 4,8,7,10 | 153 | 445 | 442 | 2040/2341 |
| 4,8,7,11 | 153 | 356 | 354 | 2039/2265 |
| 4,8,7,12 | 152 | 301 | 298 | 2041/2223 |
| 4,8,7,16 | 152 | 258 | 257 | 2040/2232 |
| 4,6,9,14 | 76 | 416 | 413 | 2198/2426 |

Here 2^(-L)<=epsilon<=2^(-U). These are rigorous distance brackets,
not exact closest-vector claims. In particular every odd vector in the
specified graded coefficient lattice has Euclidean norm at least 2^(U-1).
For the coefficient supremum norm divide this bound by
sqrt((d+1)(D+1)). It is not a lower bound on the final source pair.

The actual adjoint satisfies 6561a_(l+1)=1024a_l. All zero-evaluation
directions, with ranks 0,10,15,20,40,14, are retained and divided exactly
by 6561Q-1024. The half-character is checked against the original
specialization on every basis vector. Thus these tests concern the
actual functional, including its full specialization submodule.

The [[theory/models_computation/L11185_weighted_odd_dual_distance/_index|general parity-dual transference estimate]]
places the odd minimum between 1/(2epsilon) and rank/epsilon. A cofinal
lower bound epsilon>=2^(-eta*n^2-C*n), eta<9781/3280, in a suitable
useful grade would therefore suffice up to polynomial factors. That
bound and a useful uniform grade remain open. This is not an equivalence
with the original weighted Gamma coset or with first-minimum irrationality.

## A missing affine distance cannot be dropped

The [[theory/models_computation/L11196_source_content_geometry/_index|source-content geometry estimate]]
contains an independent affine distance delta:

```text
delta<=mu<=max(ell,sqrt(delta^2+((R-1)ell/2)^2)).
```

Here ell is the second-largest successive minimum. The lattice
Z^(R-1) direct-sum N Z with the last-coordinate functional has ell=1
and delta=mu=N. Short vectors of rank R-1 therefore do not provide
the required useful bound. The correction is to prove the missing
affine distance estimate, find a full short spanning set, or find two
affordable polynomial relations with independent complete source pairs.
Two independent pairs cannot both vanish at the same rational original.
These are valid conditional consumers, with their uniform suppliers open.
The natural Q column shift preserves the complete pair line, so it does
not manufacture the required second image.

## Degree and the refunded image are different prices

At a favorable shift J+n-1=4m, epsilon_m=0, the two supported cofactor
tuples have degrees A_n+(n-1)n and A_n+(n-1)d. By L11214 their
complete image has odd saturation L_Kstar(xi), with

```text
A_n=n(n-1)(n-2)/6,
Dstar=A_n+(n-1)d,
Kstar=10[C(d)+Jd]+11+nu+38(d-n).
```

Every nonzero candidate in that binary lattice has an explicit integral
polynomial lift. Its odd lift multiplier is removed by its own entire
pair gcd. The cubic formal degree is therefore not an obstruction to
this complete image, even though charging it literally defeats the
quadratic coefficient-height consumer.

At n=8,d=12,J=29,D=140, two lifted pairs have precision/bit height
12979/6489 and 12982/6491, with |a|>1. These are finite source witnesses.
The separate cofactor pairs themselves have the same sign but negative
paid margins in every checked case. Positivity supplies nonvanishing,
not the missing price estimate.

The whole degree-capped images in L11215 also have positive finite
margins. At n=6,d=9,J=15,D=31 the image precision is 5129; at
D=65 the larger module has precision 5128. Enlarging the module can
enlarge its image and lower its index, so these precisions cannot be
interchanged. The finite image gains do not improve the largest already
retained source range or prove any cofinal minimum bound.

The [[theory/models_computation/L11202_binary_image_useful_consumer/_index|fully refunded Gauss consumer]]
would apply if the first minimum of L_Kstar(xi) grew without bound.
That supplier is exactly irrationality of xi, stronger than excluding
positive integers alone. Congruence nesting does not prove it:
xi=1895 retains the same nonzero pair (1,-1895) at every precision.
A negative or nonintegral rational value likewise has bounded first
minimum, even though it is already outside the positive-integer target.

## Native scope and continuation

| Application | Exact scope |
| --- | --- |
| GE_bin source-paid credit | No quadratic representation for arbitrary GE histories is supplied; unchanged roots and native credit remain separate. |
| Three ratios | Untested: the strict quadratic assignment argument does not apply to tied linear exponents. |
| Mixed-block phase | No identification of the complete cumulative graph and return blocks with this scalar source is supplied. |
| Complete Thue reset | Acts on this complete calibration, with both components and every original head retained. |
| Fixed-u0 stabilization | Does not acquire an arbitrary H1 tape or an infinite realization at a fixed ordinary u0. |
| Native re-entry | No full-price continuation from the actual source and donor history is supplied. |
| Common-endpoint tail | No common-endpoint family estimate or global primitive-run bound follows. |

The exact signed cycles through 5 and 17 and quinary cycles through 13
and 17 have no supplied quadratic-Thue representation. Their rational
source lattices retain zero lines, so the generic Gauss consumer cannot
give them unbounded nonzero paid margins. These source and price
hypotheses prevent false exclusion. No density, 2-adic survivor or
changing finite positive lift replaces one fixed ordinary original.

The next attack can use the tested actual-character metric or the
explicit complete-image lifts. It must supply source-sensitive growth:
a useful half-character distance bound, an affordable representative,
or arithmetic excluding a persistent bounded rational line. The complete
interval product supplier and a nonlinear relation controlling the
actual original coordinate remain separate alternatives in
[[research/models_computation/source_arithmetic_tools/mahler/interval_arithmetic|the interval and radical analysis]]. Their open
inputs are not proved by these polynomial identities.

## Even-block continuation

The [[theory/models_computation/L13106_even_block_polynomial_lifting/_index|uniform conditional even-block lift]]
removes shift-dependent head norms and uncontrolled denominator primes
for even consecutive pivots. Its
[[research/models_computation/source_arithmetic_tools/mahler/even_blocks|complete free-module and parameter tests]]
retain polynomial existence, final degree and useful-tail height as
separate gaps. The
[[research/models_computation/source_arithmetic_tools/mahler/integer_fibers|actual integral-fiber metric]]
retains all zero directions and the full pair refund; the continuous
quotient alone does not pay its integer lift. Native transfer remains open.
