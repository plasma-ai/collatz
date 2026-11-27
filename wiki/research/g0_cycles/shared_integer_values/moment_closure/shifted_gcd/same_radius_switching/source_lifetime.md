---
name: research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/same_radius_switching/source_lifetime
title: "Complete-source reconstruction and lifetime"
desc: "A unique primitive lattice ray retains every adjacent source and future, but its conserved denominator leaves a uniform lifetime estimate open."
tags: []
sources: []
created: 2026-10-29T15:40:00Z
updated: 2026-10-29T18:20:58Z
---

# Complete-source reconstruction and lifetime

***

The target remains D not dividing CS for every positive-closing A/B word,
where a=3^266, b=2^422 and

```text
C = 310369601280422700989674066019429196920747677297323405336958853511641,
K = 5C = 1551848006402113504948370330097145984603738386486617026684794267558205.
```

This is the ordinary physical common-coast class in the
[[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/same_radius_switching/_index|whole switching sketch]].
The complete return divisor D=Q-P and every multiplicity are retained.
The exact characterizations below are author-recorded, tier 0; the universal
ordinary-cycle exclusion remains open. A quantitative lifetime estimate is
an auxiliary, not a replacement target or an established consequence of Collatz.

## Complete paths, not independently chosen edges

Fix radius j and t consecutive edges, with j past letters and j+t+1 future
inputs. Let R,L be the offset-one least residue and modulus of this entire
context, and M_0 its initial radius-j modulus. Then L/M_0 is the product of
the t appended dyadic factors. At any fixed positive odd offset d, an initial
zero source is exactly

    z=d*R-L*h,  0<z<M_0,  h an integer.             (1)

For prefix products P_l,Q_l and intercept U_l, every endpoint obligation is

    0<P_l*z+d*U_l<Q_l*M_l,  0<=l<=t.             (2)

The extended context supplies all integral rows and every future input.
[[theory/g0_cycles/shifted_gcd/L11919_complete_path_primitive_rays/_index|L11919 proves this simultaneous lattice formulation and its primitive-ray reduction]].
For any cap Dmax with L>Dmax*M_0 there is at most one primitive ray

    (d,h,z)=g*(delta,eta,zeta),  gcd(delta,eta)=1.

If L>2*Dmax*M_0, eta/delta is a continued-fraction convergent of R/L.
Both Dmax=C and Dmax=b-a meet this condition after one appended future.
This is an exact finite reconstruction procedure at every radius, not a
uniform exclusion of its solutions.

For a reconstructed primitive source, let zeta_l be its actual trajectory
at the fixed offset delta. All intermediate zero conditions reduce to the
single ceiling

    g<=min(floor(Dmax/delta),
           min_l floor((M_l-1)/zeta_l)).          (3)

At actual C require delta|C and take only g=C/delta. The original-K source
is Z=5g*zeta_l, so its least-source qualification replaces each endpoint
floor in (3) by floor((M_l-1)/(5*zeta_l)). Scaling to another offset or
choosing a different ray cannot repair the actual source's failed input.

Odd scaling preserves every exact dyadic valuation. A reconstructed ray
therefore has at most one future A/B continuation. A next valuation outside
{422,423} kills every eligible odd scale; an allowed input still has to pass
the next endpoint inequality. These are two distinct exit mechanisms.

## Why the natural Euclidean ranks do not supply escape

For one fixed actual source z, successive extended residues satisfy

    R_(t+1)=R_t+k_t*L_t,  L_(t+1)=B_t*L_t,
    B_t=2^(422+x_appended),  0<=k_t<B_t.

Writing h_t=(C*R_t-z)/L_t gives

    B_t*h_(t+1)=h_t+C*k_t,
    delta=C/gcd(h_t,C)=C/gcd(z,C).                (4)

The reduced denominator is conserved. At adjacent phases with both full
contexts retained, the exact offset-one intercept c_i^(1) gives

    B_i*h_(i+1)=A_i*h_i-C*c_i^(1),
    h_(i+1)=A_i*B_i^(-1)*h_i modulo C.           (5)

Here A_i and B_i are the corresponding ternary and dyadic boundary factors.
They are units modulo C. Thus moving the phase does not produce denominator
growth either. The 32 possible primitive offsets are precisely divisors of C,
as in [[theory/g0_cycles/shifted_gcd/L11913_actual_offset_divisor_split/_index|L11913's complete-word divisor split]].
The closing denominator q=1 is a different quantity and can coexist with
any such primitive offset delta. In particular delta=1 remains present,
with reduced numerator zero.

The exact error z/(C*L_t) shrinks under extension. The changed-offset all-A
fixed point d=b-a,z=b persists while its convergent indices after one through
six extensions are 256,256,258,256,254,236. Neither direction of index
monotonicity holds there. The ceiling (3) can stabilize on a periodic orbit.
These are complete controls for generic rank proposals; their offsets exceed
C and they do not refute a target-specific lifetime theorem.

## Nested and distant contexts supply no independent divisor

Write rho_fine=rho_coarse+M*t. The exact two-radius identity of
[[theory/g0_cycles/shifted_gcd/L11918_source_residual_compatibility/_index|L11918]] is

    A*B*c_fine=c_coarse+A*t_i-B*t_(i+1).          (6)

A coarse zero of the same ordinary source remains a zero at a finer compatible
radius. Fine zero need not be coarse zero; the 844-bit lift is retained in
[[theory/g0_cycles/shifted_gcd/L11906_adjacent_source_coordinates/_index|L11906's source controls]].
Along a genuine coarse-zero run both lift digits vanish, so (6) creates no
additional nonzero term.

For a complete closing word, E_i=(d*S_i-D*rho_i)/M_i is integral and
gcd(D,E_i)=gcd(D,d*S_i). Both nesting and comparison of independently chosen
endpoint radii preserve this same full gcd. Choosing minimum and maximum
phases supplies no new divisor. An estimate on representatives, local
population or lifetime is still needed; the identities do not prove that
every counting method reduces to a logarithmic height-range bound.

Similarly, a nonvanishing test on every context edge does not test an invariant
restricted to edges actually reachable from a least source. In the finite
actual-C domains at radii 0 through 5, all 4,16,64,256,1024,4096 tested edges
have nonintegral next carry from h=0. Such all-edge residue histograms cannot
refute an invariant on the retained-source subset. No all-radius residue or
equidistribution conclusion follows from that finite observation.

## Exact finite tests

The [[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/same_radius_switching/evidence/_index|executable evidence]] independently compares
continued-fraction reconstruction with 188213 small direct enumerations and
the floor-sum helper with 34216 small enumerations. For each j=0,1,2,3 and
t=1,2,3 it enumerates every word of length 2j+t+1, a total of 2380 contexts.
There is no initial ray at any positive odd d<=C in this finite domain.

At the larger control cap b-a the complete counts are:

| j | edges | contexts | initial pairs | all zero pairs | all zero pairs with d<b-a |
|---|---:|---:|---:|---:|---:|
| 0 | 1 | 4 | 1 | 1 | 0 |
| 0 | 2 | 8 | 1 | 1 | 0 |
| 0 | 3 | 16 | 1 | 1 | 0 |
| 1 | 1 | 16 | 2 | 1 | 0 |
| 1 | 2 | 32 | 1 | 1 | 0 |
| 1 | 3 | 64 | 1 | 1 | 0 |
| 2 | 1 | 64 | 5 | 2 | 1 |
| 2 | 2 | 128 | 1 | 1 | 0 |
| 2 | 3 | 256 | 1 | 1 | 0 |
| 3 | 1 | 256 | 29 | 26 | 25 |
| 3 | 2 | 512 | 1 | 1 | 0 |
| 3 | 3 | 1024 | 1 | 1 | 0 |

At j=3 the 29 initial pairs lie on 20 primitive rays. Some rays admit several
odd scales; accepting the primitive direction alone would overcount complete
zero paths. The all-A boundary point is the persistent member in this table.
The absence of another two-edge member is only a finite result.

The lifetime test follows every primitive one-edge ray. Apart from the boundary
point, there are 24 primitive rays over radii 1 through 3. Each follows exactly
j+2 prescribed inputs and then exits at the next valuation:

| j | transient rays | initial pairs | zero-edge pairs | next valuation counts over rays |
|---|---:|---:|---:|---|
| 1 | 1 | 1 | 0 | 1:1 |
| 2 | 4 | 4 | 1 | 1:3, 2:1 |
| 3 | 19 | 28 | 25 | 1:8, 2:2, 3:7, 4:2 |

Every odd scale fails that same next input. Some scales already fail an earlier
zero-carry condition. These are exact terminal certificates, not evidence that
every large-radius source has short lifetime. The nonvacuous lifetime examples
are at changed offsets; there is no actual-C entry ray in this tested domain.

Complete cyclic words 0,01,00101,001011 at their exact ordinary-clearing
offsets test conservation and adjacent transport, with every phase in the
lowest fifth at period radius. All four offsets exceed C. Native 3x-1 and
5x+1 cycles pass 68 reconstruction checks, and 56 native adjacent-radius
squares include 46 zero squares. These controls remain allowed.

## What an escape estimate would buy

Whole-cycle packing already gives

    h_max >= (2109/5)*(log2(m)-1)

in original coordinates Z=5z. Summing separate height bands gives a weaker
bound. The exact positive-three step estimates give downward speed below
2/5 and upward speed below 37/200; their reciprocal sum is 585/74.

[[theory/g0_cycles/shifted_gcd/L11920_conditional_zero_path_escape/_index|L11920 proves the conditional consumer]]:
if x=log2(m)>3125 and h_min<353+15*x, then a bound of
6000*(j+1)+600000 on consecutive original-K zero phases along paths with
distinct sources would exclude that cycle. These period and minimum-height
conditions are explicit hypotheses of that consumer.
[[theory/g0_cycles/shifted_gcd/L11924_repaired_lifetime_consumer/_index|L11924 supplies the range and identifies the exact low-arc hypothesis]],
using a finite source census, certified continued fractions and the
published Rhin bound. The uniform lifetime estimate remains open. The remaining positive margin is exact; no decimal
rounding or 2^-6000 additive-error estimate is needed.

A bound on all zero walks, including repeated sources, is stronger than this
distinct-path estimate. Any finite bound of the former kind already excludes
a closed itinerary by repeating its all-zero period-radius walk. The
quantitative height calculation is useful for the latter, weaker input.
Neither bound has been proved. Acyclicity alone gives a finite graph bound;
it does not give the proposed radius-linear bound.

Two direct transfers are unavailable. First, the finite ordinary source
z=rho_C(001 at phase zero, radius three)+M, where the word is extended
periodically only to specify this finite context, has 3379 bits and lies above
2^3375/5. It retains four physical inputs and positive u=2 modulo 243, yet
C/(alpha*z)>2^-6000. That floor does not imply the proposed error estimate.
It is not a cycle counterexample. Second, in the
[[theory/g0_cycles/shifted_gcd/L11912_native_coast_embedding/_index|native coast embedding]],
put H=156 and X=y+d=(2^H-1)z/2^H. The next boundary is

    X_next=(3/2)^r*X/2^H+(1-2^-H)*d.

It is an affine reset, not an uninterrupted pure-power sequence. For the same
finite source, pure multiplication is integral through exponent 266 and has
fractional part 1/2 at exponent 267, after the actual path has reset. No
theorem about an uninterrupted sequence can be applied through this false
identity.

## Remaining construction

The primitive source and its offset are fixed at entry. Seek a terminal
certificate or a paid rank forcing either an actual future valuation outside
{422,423} or a failed original-K bound 5*g*zeta_l<M_l. The concrete operations
for both exits have been implemented and tested above. A radius induction
would also have to control newly appearing fine-radius sources; it cannot
project fine zero to coarse zero.

The missing uniform residence estimate is unknown. Denominator conservation
rules out the proposed denominator-growth calculation as its supplier, and the
changed-offset controls invalidate generic index or error ranks. They do not
exhaust source-conditioned ranks using the actual C and positive-three
arithmetic. The difference-payment, reference-payment and selected-gcd
alternatives remain open as stated on their own pages. No method barrier or
universal switching exclusion is claimed.

The [[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/same_radius_switching/escape_suppliers|exact escape-supplier analysis]]
retains the dyadic lift recursion, physical-source first tests, corrected
height comparisons and the failure of a common-offset first-return repair.
