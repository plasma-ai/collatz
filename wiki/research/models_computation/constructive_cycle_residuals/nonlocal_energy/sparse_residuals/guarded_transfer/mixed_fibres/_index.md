---
name: research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/guarded_transfer/mixed_fibres
desc: "Mixed affine images and exact zero-subtracted pair counts repair finite horizon failures; ordinary source selection remains open."
tags: []
sources: []
created: 2026-10-29T01:25:00Z
updated: 2026-10-29T03:56:10Z
---

# research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/guarded_transfer/mixed_fibres

[[research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/guarded_transfer/_index|..]]

[[research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/guarded_transfer/mixed_fibres/dual_orientation|dual_orientation]]: The zero-free binary orientation has exact orbit minimum and explicit forward-source costs.

[[research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/guarded_transfer/mixed_fibres/evidence/_index|evidence/]]: Complete original words, exact coefficient witnesses and mandatory integer replays for mixed fibres.

***

The target is exclusion of nonterminal positive integer 3x+1 cycles.
One assumed ordinary cycle supplies a complete primitive source with original
D=2^A-3^K, all rotations and actual maximal-block quotients odd positive
integers, rotations greater than one, an exponent-one unit and 4A<7K.
The [[research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/guarded_transfer/_index|source preliminaries]] prove these implications.

## Current sketch

1. Retain the complete source, its original D and the mass-five unit u.
2. [[theory/models_computation/L9664_matched_source_horizon/_index|The matched-horizon counterexample]] rules out forcing a visit
   by ternary depth K or binary depth A on every eligible rational source.
   The source has K=190537, A=301994 and 287611 coordinates. All 575222
   channels avoid both horizons. This refutes a proposed sufficient
   statement, not integer-cycle exclusion.
3. [[theory/models_computation/L9665_mixed_affine_two_fibre_constructor/_index|The mixed affine and two-fibre constructor]] retains exact
   zeros and permits both primes and growing source windows. Each normalized
   image has an explicit integer source lift. A single small image, or a
   strict pair counted after zero removal, supplies the literal contradiction.
4. **[GAP 1.]** Force such a single or pair somewhere on the complete
   ordinary source from its recurrence, closure, positive heights and the
   sign of the 3x+1 offset. No such strictness bound is proved.
5. Every even-sum integer image is even, so a nonzero image of magnitude
   below two contradicts step 1. This is where one ordinary source matters.

The ordinary-source supplier is equivalent to the target by this consumer
and vacuity. Target equivalence does not prohibit new consequences of the
source equations. No proof of a general impossibility of source-dependent
selection follows from every ordinary channel having norm minimum one.

## Exact two-fibre instances

With J=2048 the two complete hard sources give:

| Source/channel | Distinct images | Exact-zero pairs Z | Near pairs B | Strict pairs P | First depths | Support | Mass | Height | Literal value |
| --- | ---: | ---: | ---: | ---: | --- | ---: | ---: | ---: | ---: |
| K=15601, q_164+1 | 1731 | 385 | 68594 | 68209 | 14,19 | 7 | <2^49 | <2^48 | 1.08904334467 |
| K=190537, q_2-1 | 1711 | 411 | 437 | 26 | 82,301 | 6 | <2^511 | <2^510 | 1.08170282425 |

Both pools have 2049 indexed images. The depths are the first successful
prefix for that selected channel, not a source-wide minimum. The exact
coefficients and all individual division costs are in the corresponding
`evidence/assets/two_fibre_source_*.json`. Subtracting either displayed literal
residual from the source unit gives a nonzero odd residual of magnitude
below one at mass cost at most five, by direct subtraction from the unit.
The residual cannot equal one: its original numerator is even and D is odd.

The calibrations (1,2,2) and (1,1,3) illustrate the zero issue. Their selected
H=1 channels have only the normalized image 1/5: all 2098176 pairs in the
2049-image pool are exact zeros. The single-image consumer succeeds there.
The proposed finite supplier must therefore allow a single small image OR
a nonzero small pair, not require positive pair mass on every channel.


## The diagonal mixed orbit and genuine extensions

The computational first test uses h_j, the nonzero centered representative
of D*6^(-j) modulo M. It realizes

    t_j=(6^j h_j-D)/H.

Normalize h_j by its two- and three-parts and call the signed primitive
numerator z_j. The exact raw valuations are b+j+v_2(h_j) and
s+j+v_3(h_j). A visit |z_j|<D supplies a nonzero small norm. A magnitude
visit |h_j|<D is a sufficient way to find one; it is not the entire
two-dimensional group search.

At 297/5 both shifts of both separate orientations have minimum five.
The a+1 mixed channel has H=151 and S=2. Its diagonal depth 31 gives
h=3, t=26353182483266228094013 and

    F=(t+2)+t*a, raw numerator=2^32*3^32,
    sigma(F)=1/5.

Thus the mixed construction extends the separate orientations. The
coefficient mass is at most 158119094899597368564088 and height at most
105412729933064912376058. This is a point test, not a closed source.

At 871/5, H_+=73 and H_-=433. The complete groups have orders 36 and
216, and both minima are five. Indeed these primes make -1,2,3 quadratic
residues and 5 a nonresidue, while every nonzero integer of magnitude below
five is a residue. Hence even the full mixed family is not a pointwise
nonintegrality test. This counterexample does not settle source selection.

The complete K=190537 source has a mixed q_2-1 visit at depth 181153.
The raw valuations are 181156 and 181154, with norm approximately
0.22521751916234495. Its actual-source compiler uses forward length 118255,
weight 181159, and backward length 181154, weight 287921. The resulting
even-sum literal vector has support four, mass below 2^287917, height below
2^287916 and value approximately 0.774782480837655 in (0,1).
The exact coefficients and original numerator/denominator are in
`evidence/assets/compiled_mixed_source_190537.json`. This succeeds on the word where both
separate physical-word horizons fail; it does not prove a mixed horizon.


## Fixed source-window cylinders and collision structure

For the two successful finite pairs, freeze the actual supplied parameters,
unit edge, quotient block and backward/forward source windows. The scalar
literal residual is an exact affine function of the chosen quotient a:

    R(a)=(alpha*a+beta)/C, alpha>0.

Every source with those windows has the same identity, because the two
compilers use only those source relations. It is a forbidden residual on
the open height interval

    -beta/alpha < a < (2C-beta)/alpha.

The exact rational endpoints and coefficients are in `evidence/output/cylinder_*.json`, regenerated from the retained coefficient certificates.
For the K=15601 source, the maximum backward and forward lengths are both
21; the interval is approximately (-0.999999978961,26387.82644434), and
the actual q_164 is approximately 14368.28790642. For the K=190537 source
the backward length is 304 and forward length 205. Its upper endpoint is
approximately 26624639.05643389 and the actual q_2 approximately
14399974.09015335. Its lower endpoint is extremely close to one but is
not exactly one; the exact rational value, not a rounded endpoint, is used.

This is a conditional source-cylinder theorem. Universal occurrence of a
suitable cylinder with a coordinate below its cap is not proved.

The identity was also replayed on eight new complete sources obtained by
swapping unequal adjacent letters outside the frozen windows. The original
coefficient vector was kept fixed, and all eight still satisfy its height
condition. Their exact values differ even when the displayed decimals agree.

The height cap does not follow from this window, K,A,D and positivity alone.
Keep the window and unit edge fixed and sort all other exponents in descending
cyclic order. This preserves the complete word's weight, exponent counts and
primitivity. The chosen quotient then has a 3824-bit integer part at K=15601,
and a 54520-bit integer part at K=190537, exceeding the respective caps.
`evidence/util/cylinder_extremes.py` reconstructs both full words and verifies the same
affine identity outside its height interval. This refutes that fixed-window
height supplier, not a theorem selecting a different window.

Moving to another actual block repairs both instances: q_9206 has block
length 6539 in the first reordered word; q_97025 has length 93211 in the
second. Each quotient lies in (0,1), so u-E_q is an exact even-sum literal
residual in (0,1), support three, mass at most six and height at most three.
This is a rational-source repair of the failed height test, not the
commissioned ordinary-cycle supplier. The whole-source selection remains
unrefuted by these reordered examples.

The zero pairs also admit an exact split. The normalized image at depth j
is the affine function

    (t_j*a+S-epsilon*t_j)/M_j,
    M_j=2^(b+j+v_2(h_j))*3^(s+j+v_3(h_j)).

Canonicalize its two integer coefficients and positive denominator by their
common gcd. Equal canonical triples are identical affine functions. Any
other zero pair forces a to their unique intersection (unless the two
parallel functions never meet). On the two hard sources every counted zero
pair above is an identical-function pair: 385 and 411 respectively, with
no distinct-function zero in either sampled pool.

This cannot be assumed on an ordinary source. At depths 0,...,64, summing
over the complete native lists, the numbers of distinct-function zero pairs
are 10400 (3x-1 through 5), 27759 (3x-1 through 17), 11249 (5x+1 through
13), 13058 (5x+1 through 17) and 4160 (the terminal source). Every strict
nonzero band count is zero. The selected rational calibration channels also
have distinct-function collisions at a=23/5 and a=19/5, with common image
1/5. For example their affine functions are respectively

    (a-1)/18 + (23-5a)/(18*6^j),
    (a+1)/24 + (19-5a)/(24*6^j).

Collision roots need not be integers or terminal sources.

Thirty full native/repeated source tests, with native {2,p} normalization,
retain zero strict pair mass. Exhaustion of primitive cyclic words over
1,2,3 of lengths 2 through 9 satisfying the positive-source test conditions
found 295 representatives; every one has a mixed single image by depth K.
These are first tests, not a universal count theorem.

The mixed construction also passed all thirty-six retained dilute one-block
tests at depth zero. For the unchanged compressed shadow, the actual q_0+1
channel has a mixed depth-zero visit with raw mass bound below 2^6358930.
These checks retain the original numerator and denominator and confirm
that a small depth can still have a large coefficient cost.



## Precise obstructions and repairs

[[theory/models_computation/L9667_unbounded_single_channel_pair_obstruction/_index|The unbounded one-channel pair obstruction]] has H=4670029,
complete mixed group size 1296 and minimum numerator pair gap ten at D=5.
Its other shift has pair gap two. It therefore limits pointwise one-channel
selection, not whole-source selection.

[[theory/models_computation/L9666_two_shift_normalized_difference/_index|Unlimited both-shift selection]] attains exactly 2g/D,
g=gcd(N,D), with finite costs. On the two complete hard sources its
representations have supports five and four and masses below 2^24723 and
2^301991. It does not force g<D on an ordinary candidate. The much smaller
finite-pool costs show why source-window geometry is still useful data.

## Reciprocal identity and its scope

For Lambda=log(2^A/3^K), positive closure gives

    sum_i log(1+1/(3x_i))=Lambda,
    3 Lambda <= sum_i 1/x_i <= 3(exp(Lambda)-1),
    min_i x_i >= 3^(K-1)/D.

The first inequality follows from log(1+y)<=y, and the second from
product_i(1+y_i)>=1+sum_i y_i for positive y_i=1/(3x_i). The minimum
bound follows termwise from the full affine numerator. The sharper upper
bound 3 Lambda/(1-1/(6x_min)) requires x_min>1/6. Without that hypothesis
it fails at the complete word (5), whose coordinate is 1/29. These identities
do not force a strict residual band. Treating channel events as independent
is an unproved heuristic, and it predicts false positives on native integer
controls; it is not used by the complete horizon check.

## Algebraic repairs and literal selection

The [[research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/guarded_transfer/full_source_algebra/_index|full-source algebra argument]] retains all rotations
without assuming gcd(K,A)=1, proves small conjugate components irrational,
and supplies a conditional finite shifted-norm detector. The same account
gives elevated local cylinders, so a globally selected local formula need
not be a bottom-window obstruction. These results repair intermediate
claims without supplying the ordinary-source strictness in step 4.

## Exact remaining link

A concrete surviving sufficient assertion is: on every eligible complete
source, among all actual channels and the mixed observations j=0,...,K,
there is a single primitive numerator below D or a nonzero pair gap below
2D. It passes the tests above. The two complete old-orientation horizon
failures do not refute it, and the point obstruction is not a complete
source. Its restriction to ordinary sources is L526-equivalent by its
consumer and vacuity; no weaker keystone status is claimed.

The needed new input is a deterministic positive lower bound after the
entire exact-zero fibre is subtracted, or a proof that one of the fixed
source-cylinder inequalities must apply. The full cycle, the sign 3x+1
and positive height have not supplied that strictness. Generic orbit
cardinality or deleting only identical-function duplicates is insufficient;
the controls exhibit the missing distinct-function collisions. Unlimited
two-shift mixing instead gives exactly g<D, with no added source exclusion.

The unrefuted finite-count/cylinder construction is a first-tested own-frame
continuation. These failures restrict particular forcing arguments; they
are not an impossibility theorem for all source-dependent selection.
No recognized external open-problem implication is known beyond the stated
ordinary-source equivalence with L526.

## Standing and verification

All general results and finite checks have author standing only. The
[[research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/guarded_transfer/mixed_fibres/evidence/_index|replay account]] specifies the complete source,
integer filter reductions, coefficient witnesses, runtime and reduced mode.
No rational bottom-window construction is the ordinary-source result.
