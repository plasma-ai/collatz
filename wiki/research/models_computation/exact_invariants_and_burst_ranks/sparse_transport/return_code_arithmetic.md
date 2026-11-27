---
name: research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/return_code_arithmetic
title: "Arithmetic of changing closed-return codes"
desc: "Exact seed formulas, bounded and growing aperiodic exclusions, unchanged-source window bounds, and the unresolved fast-switching arithmetic estimate."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T02:44:44Z
---

# Arithmetic of changing closed-return codes

The target remains the
[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/_index|full positive-source occupation estimate]].
The arguments here constrain one exact family of literal paths. They do
not cover every original source or give an estimate for every tail.
All new claims linked here have author standing, tier 0.

## Exact code and seed

The [[theory/models_computation/sparse_transport/L5169_closed_pair_return/_index|closed paired return]]
preserves X=3Y+2. Put C=16679 and Z=Y+8. Its update is

    Z'=(3^k Z+C2^k)/2^(k+11).

Its exact guard is `k=v2(Z)>=7` and
`3^(k-6)Z/2^k=1025 mod 2048`. The shifted ternary condition is

    v3(2048Z'-C)=k+v3(Z).

The last term must not be omitted before a ternary-unit hypothesis is
known. Every output is a ternary unit, and the original-entry family is
already a unit. For k>=19 all these phases expand over the positive reals.

[[theory/models_computation/sparse_transport/L5172_return_code_seed/_index|L5172 gives the complete seed and switch law]].
For K_n=sum_(i=1)^n k_i, M_n=K_n+11n,

    Z_0=-(C/2048)sum_(n>=1)2^M_n/3^K_n

is the unique binary seed. It realizes the literal code on positive
ordinary integers exactly when it is a positive integer. At a change
from center k to a different l, the active fixed-point valuation is
`k+11+min(k,l)`; it need not decrease as the center changes.

[[theory/models_computation/sparse_transport/L5170_finite_original_return_chains/_index|Every finite expanding center list has one positive original representative]],
with original rank R=2^15v and Z_0=3^14v+7. The representative depends
on the whole finite list. This proves neither existence nor exclusion
of one integer realizing its infinite extension.

## Links held and links still open

The local proof sketch has the following exact standing.

1. Literal guards, source labels and both primes are retained by L5172.
2. [[theory/models_computation/sparse_transport/L5171_fixed_period_binary_reserve/_index|Each fixed compound period consumes finite binary reserve]].
   This does not bound arbitrary changes of period.
3. [[theory/models_computation/sparse_transport/L5173_lacunary_return_codes/_index|L5173 excludes rational seeds with excessive fixed-cluster growth]],
   using the retained fixed-cluster theorem L823. Its complement is not
   simply the class of subexponential schedules.
4. [[theory/models_computation/sparse_transport/L5174_thue_morse_return_codes/_index|L5174 excludes every bounded Thue-Morse code with distinct centers at least 19]].
   Exact pair balance gives a product and a finite Padé identity.
5. [[theory/models_computation/sparse_transport/L5175_affine_return_codes/_index|L5175 excludes affine growing codes and bounds each compatible finite phase]].
   Unequal Padé degrees supply a positive valuation-minus-height margin.
6. [[theory/models_computation/sparse_transport/L5176_transported_affine_windows/_index|L5176 transports that bound through arbitrary earlier macros on the same source]].
   It retains the actual accumulated exponent K_t; it does not reset the
   source at a later entry.
7. [[theory/models_computation/sparse_transport/L5177_sparse_affine_defects/_index|L5177 excludes sufficiently sparse changes of an affine code]].
   An infinite integer code below an affine envelope needs at least
   log(N)/log(6)-O(1) defects. Defects only at powers of seven are excluded.
8. [[theory/models_computation/sparse_transport/L5179_repeated_return_reserve/_index|L5179 bounds repeated factors by the unchanged original height]].
   Full language complexity occurs with both bounded and unbounded
   repetition score; entropy does not classify the complement.
9. [[theory/models_computation/sparse_transport/L5180_positive_forms_original_source/_index|L5180 transports positive forms through changing codes and retains ternary content]].
   [[theory/models_computation/sparse_transport/L5183_coupled_form_height_witnesses/_index|L5183 gives exact two-phase height failures and a finite content repair]].
   The unbounded-precision positive-height estimate remains open.
10. [GAP] Exclude the remaining fast-switching integer codes, or produce
   an original-record payment before such a phase could persist.
11. [GAP] Cover the other literal phases and all original sources, then
   bound the full positive residual occupation. Excluding the present
   code family would not by itself complete that implication.

The whole-C energy criterion is equivalent to convergence. C implies
the restricted code exclusion, but no converse or independently confirmed
strict-weakness assertion is supplied. The appearance of an open periodicity
reformulation does not prohibit constructing an arithmetic estimate.

## Source height across a changed entry

If one integer executes t expanding macros, then

    Z_t+1 < [3^K_t/2^(K_t+11t)](Z_0+100).

This follows from a geometric bound on the additive constant, with
`(16679/2048)/(3^19/2^30-1)<99`. If the following 5r+1 centers are
b_*+di, put

    D_r=(13r^2-r)/2,
    V_r=d(21r^2+3r)/2+(b_*+11)(5r+1),
    Delta=V_r-(127/80)(dD_r+3b_*r).

L5176 gives

    log2(Z_0+100)>Delta-30-(47/80)K_t+11t,
    log2 R>Delta-38-(47/80)K_t+11t

in the original-entry family. The term K_t is the exact remaining cost
of the earlier growth. Discarding it, or summing window bounds as if
every entry had a fresh small source, would leave an unproved step.

For `k_i=20+(i-1)+1_(i is a power of 7)`, arbitrarily late windows give
`log2(Z_0+100)>t^2/8+62t+1`, t=7^j. That contradicts a fixed source.
Every fixed macro-cluster ratio nevertheless tends to one, so the result
uses more than the lacunary test.

## The surviving two-phase instance

The code `k_(i+1)=20+i+(-1)^i` is outside the held window exclusions.
Put q=c=2/3, u=2048(2/3)^20 and

    T_q(X)=sum_(n>=0)q^(n(n-1)/2)X^n.

Its exact binary value is

    H=((1+c)/2)T_q(u)+((1-c)/2)T_q(-u)
     =T_(q^4)(u^2q)+cu T_(q^4)(u^2q^3),
    Z_0=-(16679/2048)(H-1).

The required conclusion is that H is never
`1-2048z/16679` for a positive integer z. Full irrationality would
suffice, but is a stronger arithmetic target. Irrationality of each
individual T value does not exclude rationality of their combination.

The two-point statement recorded in
[[../library/vaananen_wallisser_1991_jnt/theorem_1|the Tschakaloff source window]]
does not apply: its parameter is
`1-log(2)/log(3)>1/3`, while its two-point threshold is less than 1/4.
This checks a hypothesis boundary only; no source theorem is used as a
premise here, and the boundary is not a no-go theorem for other methods.

## Exact failures of three candidate bounds

[[theory/models_computation/sparse_transport/L5178_pade_margin_counterexamples/_index|L5178 retains certified negative margins for direct, paired and phase-preserving forms]].
The margin is v2(AH-B) minus the bit length of the primitive integer pair.

| Construction | Specific failure | What it does not refute |
| --- | --- | --- |
| Direct Padé of degrees 3r,2r on the perturbed code | r=8: height 1965, valuation 1964 | Other shapes or a successful later subsequence |
| Direct Padé on the retained irregular code | r=7: height 1374, valuation 1233 | Other ways to exploit actual-code structure |
| Pair before scalar Padé | r=3: height 1482, valuation 1404 | Other coupled approximations |
| Common even denominator, m=4s | s=13: height 4017, valuation 4009 | Additional content savings or modular cancellation |

The even denominator has the exact product remainder stated in L5178.
Its leading valuation/degree ratio is at most
`(1+sqrt(17))/4<4/3<log2(3)`. Thus that degree-clearing estimate cannot
provide the required asymptotic surplus. Its initially positive finite
margins are not evidence of a uniform theorem.

A scalar two-place product does not repair the loss either. For an
integer execution,

    Z_0+(C/2048)sum_(i<=n)2^M_i/3^K_i
      =2^M_n Z_n/3^K_n.

Once Z_n is a ternary unit, the right side has valuations
`M_n+k_(n+1)` at 2 and `-K_n` at 3. The product formula with a bounded
real partial sum reproduces the existing endpoint-size constraint.
An independent small form, or another coupled inequality, is still needed.

## A target-specific repair to test

For any expanding integer macro source, Z_0>=2^19, so
`alpha=1-2048Z_0/C<0`. Suppose one can construct integers A_j>0, B_j>=0
and lower bounds V_j with

    v2(A_j H-B_j)>=V_j,
    V_j-log2(A_j+B_j) -> infinity.                    [GAP]

Under the contrary integer-source hypothesis, the integer

    J_j=(C-2048Z_0)A_j-CB_j

is strictly negative. It has valuation at least V_j and absolute value
at most `(2048Z_0+C)(A_j+B_j)`, a contradiction for large j. Positivity
therefore supplies nonvanishing without having to prove irrationality of
both values or an exact least remainder valuation. For a finite compatible
prefix giving the same congruence modulo 2^V, it already yields

    2048 Z_0 A+C(B-A)>=2^V.

The open step is the height bound, not this implication. The source
must remain the same when the precision grows.

A first test forms H modulo 2^M exactly, then uses ordinary Euclidean
convergents and balanced intermediate convergents to find A>0,B>=0 with
`AH=B mod 2^M`. It makes no optimality claim over all integer pairs.

| M | Height bit length | M minus height | Negative rational control margin |
| --- | --- | --- | --- |
| 128 | 64 | 64 | 3 |
| 256 | 128 | 128 | 3 |
| 512 | 251 | 261 | 3 |
| 1024 | 513 | 511 | 3 |
| 2048 | 1024 | 1024 | 3 |

The control is H=-5/7: every such positive pair has
`7B+5A>=2^M`, so its margin cannot grow unboundedly. The test also
constructs one positive original for each entire finite code prefix,
retains it through every macro, and checks the integer congruence and
source inequality. A positive rational value could pass the construction
with an exactly zero form; this is intentional, since only the negative
source target is to be excluded.

These finite certificates do not prove the displayed gap inequality for
unbounded precision. The coefficient series
`H_0(X)=sum c^[n odd]q^(n(n-1)/2)X^n` satisfies exactly

    H_0(X)=1+cX+qX^2 H_0(q^2X).

Shifting the index by two proves the identity and preserves its parity
weight. The [[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/positive_forms|positive-form continuation]]
retains the exact recurrence pullback, the full ternary-content repair,
coupling before elimination and free-coefficient lattices. Their missing
input is a structural positive-vector height estimate at unbounded
precision, with the same source and its actual previous exponent.
The [[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/guarded_exits|guarded-exit continuation]]
instead obtains actual half-rank mergers on two logarithmic-cost classes.
Neither continuation covers all original integer paths.

## Controls and scope

The [[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/codes/_index|exact evidence]]
retains the arithmetic identities, actual guards, failure certificates
and finite positive-form test. The principal source (16,28223) and the
triple source (24,1104508127) have no guarded site of this return on their
complete literal paths to 1. Their path lengths are 226 and 433 shortcut
steps. This is a scope diagnostic, not a selector for either source.

The recurrence and its words use the literal 3,+1 arithmetic. Native
3x-1 cycles through 5 and 17,41, and 5x+1 cycles through 13 and 17,27
remain quadratic-energy controls; an infinite simple ray retains linear
energy. Every original source atom and every unequal-time merger remains
in the full positive norm. A local arithmetic exclusion neither removes
one atom nor bounds the global positive remainder.
