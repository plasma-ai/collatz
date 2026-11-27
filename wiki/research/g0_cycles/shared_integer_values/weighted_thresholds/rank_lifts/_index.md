---
name: research/g0_cycles/shared_integer_values/weighted_thresholds/rank_lifts
desc: Minimal shared integer lifts give commuting nonlinear threshold refinements and finite residue detection; exclusion of zero absorption for ordinary positive unit sources remains open.
tags: []
sources: []
created: 2026-10-27T18:40:00Z
updated: 2026-10-27T20:26:26Z
---

# research/g0_cycles/shared_integer_values/weighted_thresholds/rank_lifts

[[research/g0_cycles/shared_integer_values/weighted_thresholds/_index|..]]

[[research/g0_cycles/shared_integer_values/weighted_thresholds/rank_lifts/evidence/_index|evidence/]]: Exact reconstruction of rank lifts, commuting carry refinements, residue-depth counterexamples, large rational sources and eight literal integer controls.

[[research/g0_cycles/shared_integer_values/weighted_thresholds/rank_lifts/mixed_residual_area/_index|mixed_residual_area/]]: Full binary/ternary residual area has a strict unit-sensitive initial value; exact coarea and monotonicity failures isolate first-loss propagation.

[[research/g0_cycles/shared_integer_values/weighted_thresholds/rank_lifts/perron_cuts/_index|perron_cuts/]]: Perron carry budgets telescope in rank-gap radix coordinates; exact unit-source witnesses refute two mixed-prime sign suppliers, leaving the coupled terminal-zero exclusion open.

***

The target is to exclude nontrivial positive integer cycles of
U(y)=(3*y+1)/2^v_2(3*y+1). The construction keeps the actual
increasing order of one connected rational comparison source and
one integer lift at each shared vertex. The lift changes at each
refinement. Its exact row residuals determine nonnegative weights
on the rank thresholds. This supplies a concrete nonlinear update,
but no strict inequality excluding an ordinary integer source.

## Sketch and exact open link

1. A nontrivial ordinary cycle supplies distinct odd values y_i>1,
   positive exponents e_i, and literal rows A*y=1, where
   (A*v)_i=2^e_i*v_(i+1)-3*v_i. Put E=sum e_i,
   D=2^E-3^K>0 and let q be the common reduced denominator.
   Rational sources obey the same rows; ordinary closure requires q=1.
2. Compute the actual order sigma and residues modulo an even M
   prime to q. Construct the minimal increasing integer profile h
   in those classes with first entry at least three.
   [[theory/g0_cycles/L2599_ordered_rank_carry_refinement/_index|L2599]]
   identifies exactly when all single and pair residue floors pass.
3. Retain both incidences through k=(A*h-1)/M. Binary and ternary
   refinements select a new profile by bounded nonnegative threshold
   increments, and the two refinements commute as vector maps.
   They cover all positive exponent words, including words without
   an exponent-two row.
4. [[theory/g0_cycles/L2600_residue_detection_height_bound/_index|L2600]]
   proves that any nonintegral source fails a single floor at an
   admissible modulus above 3*max(y)+1. Integer sources instead
   survive every floor and eventually enter k=0. Conversely k=0
   identifies an integer source exactly.
5. **[GAP 1]** Prove that the actual rank initial state of a nontrivial
   positive multiplier-three unit source cannot reach zero. The
   quotient invariant below detects q>1 when it is already known;
   it does not establish it. Zero exclusion on this domain is
   equivalent to the whole target, not an independently confirmed
   weaker keystone. No such rank-sensitive exclusion is proved here.
   [[theory/g0_cycles/L2601_rank_gap_radix_terminal/_index|L2601]]
   identifies the threshold increments as ordinary radix digits of
   the rank-gap excesses. Every nonzero integer profile has a last
   dyadic step whose binary and ternary refinements both absorb.
   The missing exclusion must therefore use the full literal-unit
   row incidence, beyond separate threshold digits or commutation.

All proved statements here are author-recorded. The target remains
open. The tests validate a construction to investigate at step 5;
they do not newly exclude a class of possible integer countercycles.

## What a fixed collection of floors does and does not say

At a fixed word, A*y=1 has one rational solution. For rational
nonnegative weights w_j on adjacent sorted gaps, let c be the
corresponding balanced coefficient vector and solve A^T*a=c.
The rational solution a is unique and

    sum_j w_j*(y_sigma(j+1)-y_sigma(j))=a^T*1.

This certificate is strict against the odd-integer floor 2*sum w_j
if and only if the weighted gap deficit is negative. Some such
weighting exists if and only if one adjacent gap is below two.
Real weights would give real, not necessarily rational, a; rational
weights already suffice for existence by selecting a failed floor.

More generally, for a specified family of linear lower bounds at a
fixed point, a failing nonnegative combination exists exactly when
at least one constituent bound fails. This is a fixed-point feasibility
observation. It does
not classify signed balanced cuts, nonlinear source-conditioned
selection, or all proofs using the floors. Soundness on integer
sources also does not prohibit a separate arithmetic proof that
the hypothesized integer-source domain is empty.

Spacing alone does not detect every nonintegral source. For
e=(1,1,1,1,4), the source is

    y=(211,323,491,743,1121)/13,
    min adjacent gap=112/13>2.

This same source defeats the combined one-row local floors. The
outgoing exact valuation and incoming equation respectively give

    y_i=3^(-1)*(2^e_i-1) mod 2^(e_i+1),
    y_i=2^(-e_(i-1)) mod 3.

The resulting CRT residues are (7,11,11,11,5) modulo
(12,12,12,12,96). Every single lower bound at least three and
every ordered-pair lower bound modulo the gcd of the two moduli
passes. The exact rows are 2^e_i*n_(i+1)=3*n_i+13. Common
modulus 12 still misses it; modulus 24 detects it. This refutes
the local supplier, while leaving longer residue selection available.

## Residues from both directions

Let S_j be the cumulative exponent sum in j forward rows from
phase i. Taking r rows with S_r>=S gives

    y_i=-sum_(j=0)^(r-1) 2^S_j/3^(j+1) mod 2^S.

Let B_j be the exponent sum in the j predecessor rows. Taking T
such rows gives

    y_i=sum_(j=1)^T 3^(j-1)/2^B_j mod 3^T.

The omitted terms contain 2^S and 3^T respectively. The denominator
q is prime to six, so both identities hold for rational unit sources
as well as for integers. CRT recovers the actual class modulo
M=2^S*3^T; it does not assert integrality. The evidence checks
these two truncated formulas at all 34010 phases of the offset-13
source, the word from 899, the retained L2185 word, and both long
ordinary-prefix shadows, using S=15 and T=6.

## Minimal rank lift and exact row refinement

For residues r_i in [0,M), start at the least integer at least three
in class r_sigma(0). Each next gap of h is the least positive
representative of the next residue difference, taking M when the
two residues agree. This is the unique coordinatewise minimal
strictly increasing integer profile in the actual order. Its rise is

    h_sigma(K-1)-h_sigma(0)
      =r_sigma(K-1)-r_sigma(0)+M*N,

where N counts the adjacent nonincreases, including ties, in the
ordered residue list. Set d=y-h. All single and pair floors pass
exactly when

    d_sigma(0)>=0,
    d_sigma(j+1)-d_sigma(j)>=0 at every adjacent rank.

The implication to all longer pairs follows by summing adjacent
positive lifts; the least single and adjacent pairs prove necessity.
The exact checker also compares this scan with direct enumeration
on 800 small point/modulus instances.

With general odd multiplier m and integer forcing c, use
A*y=c*1 and k=(A*h-c*1)/M. Integrality of k follows from the
actual classes, with one h_i shared in both rows. The row identity is

    y-h=-M*A^(-1)*k.

For p=2 or p=m, select digits b by

    p=2: b_i=k_i mod 2,
    p=m: b_(i+1)=-2^(-e_i)*k_i mod m,
    0<=b_i<p.

Define t by its first rank entry b_sigma(0) and adjacent differences
equal to the least nonnegative differences of b modulo p. Then

    h'=h+M*t,
    k'=(k+A*t)/p.

The base coefficient and all rank-threshold coefficients of t lie
in {0,...,p-1}. L2599 proves that h' is the minimal lift at p*M
and that both orders of binary/multiplier refinement agree, including

    t_2+2*t_(m after 2)=t_m+m*t_(2 after m).

The outgoing row supplies the binary digit and the incoming row
supplies the multiplier digit. This is a changing selection of
actual vertex values, not transport of a fixed cut core or an
unweighted crossing count. In particular it does not preserve the
old balanced selector's value 2/q. It still has no proved strict
exclusion at q=1.

Negative or mixed residual signs alone are insufficient. For
m=3,c=1,e=(1,1,3),M=2, the source (19,31,49)/5 has
h=(3,5,7), k=(0,-1,1), and all floors pass. Its integer clearing
with c=5 has the same h and k=(-2,-3,-1). For m=5,c=1,
e=(1,1,5),M=10, the integer source (13,33,83) has
h=(3,13,23), k=(1,-2,-2), and again all floors pass.

## Height detection and the zero boundary

For c>0, D=2^E-m^K>0 and H=max y, L2600 shows that all
least nonnegative residues can lie below y at M>m*H+c only if
they equal y and y is integral. The proof uses that each residual
A*r-c*1 is a multiple of M greater than -M, hence nonnegative,
and A^(-1) has strictly positive entries. Thus a nonintegral unit
source has a failed single floor by any admissible M>3*H+1.
This sufficient bound has no denominator factor.

At M=2, a nontrivial ordinary integer candidate starts from
h_sigma(j)=3+2*j and k_0=(A*h-1)/2. As M grows, an integer
source eventually has h=y and k=0. In the finite group
Z^K/A Z^K, the exact updates give

    p*[k']=[k],
    2*[k_0]=-[1].

The group has order abs(D), prime to 2*m, so multiplication by
both refinement factors is invertible. The order of [1] is the
common reduced denominator of A^(-1)*1. Thus the invariant
already rules out zero when q>1, and allows it when q=1. It
forgets the actual order sigma. The missing input is a constraint
on simultaneous binary/ternary zero ancestry in the actual rank
survival cone, using m=3 and c=1. No invariant stronger than the
denominator test is supplied here.

## Finite tests and false short-depth bounds

An ordinary prefix word from (a,K) means the first K exact odd
exponents starting at the positive integer a, then closed as a
rational source. It need not close as that integer. The two
shadows use the first 37 exponents from 31 followed by respectively
9482 ones and 5549, or 8817 ones and 5160. The L2185 word is the
retained input of the
[[theory/g0_cycles/L2185_all_rank_four_value_obstruction/_index|all-rank
simple-four-value obstruction]]. The table gives the first S>=1
at which some single or pair floor fails.

| Source | Ceiling of log2 minimum gap | M=2^S | M=3*2^S | M=6^S |
| --- | ---: | ---: | ---: | ---: |
| Prefix (573,29) | 3 | 9 | 5 | 2 |
| Prefix (903,29) | 4 | 8 | 7 | 4 |
| Prefix (3073,29) | 4 | 8 | 6 | 3 |
| Prefix (2043,46) | 2 | 3 | 1 | 1 |
| Word (1,1,1,1,4) | 4 | 4 | 3 | 2 |
| L2185, K=15601 | 15 | 15 | 14 | 6 |
| Ordinary-prefix shadow, K=9520 | 0 | 1 | 1 | 1 |
| Ordinary-prefix shadow, K=8855 | 0 | 1 | 1 | 1 |

The large word has minimum gap in (19384,19385), minimum value in
(68919,68920), and reduced denominator of 24712 bits. Both shadows
already have a gap below one, so they are not difficult spacing
instances. These tests do not settle an unspecified absolute
constant in a bound using only the minimum gap.

The specific bound S<=ceil(log2 minimum gap)+4 for M=3*2^S
is false. The word from (899,29) is

    (1,4,3,1,1,1,1,4,1,2,1,1,2,1,1,1,2,3,1,1,2,1,2,1,1,1,1,1,3).

Its minimum gap is 11476067813812/1738366812781, strictly
between four and eight. All floors pass through S=7 and fail at
S=8. At M=384 the lift follows the ordinary trajectory from 899
through 26 rows; only its last three residuals are nonzero,
(-1,-2,5). At M=768 the ordered gap from phase 0 to phase 26
has floor 564 and fails. The forward-only bound on (573,29)
already needs an additive constant at least six. No unbounded
excess or failure for every absolute constant has been proved.

The least phase alone is also insufficient for the displayed depth
claims. Its dyadic single floor first fails at S=40 on (573,29)
and at S=43 on (2043,46), whereas the full rank tests fail at
9 and 3. On the latter word its single 6^S floor first fails at
S=19. A record-phase test cannot inherit the global table's depths.

The refinement check starts at M=2, and alternately doubles and
multiplies by m. Stage zero is the initial lift. At every stage it
checks the direct profile, every shared row, the rank-loss criterion,
and both orders of refinement. It runs 24 stages on the five prefix
words, L2185 and all controls, and eight on each shadow.

| Nonintegral source | First failed stage | First zero stage |
| --- | ---: | --- |
| (573,29) | 4 | none in checked stages |
| (903,29) | 6 | none in checked stages |
| (3073,29) | 6 | none in checked stages |
| (2043,46) | 2 | none in checked stages |
| (899,29) | 6 | none in checked stages |
| L2185 | 12 | none in checked stages |
| Shadow K=9520 | 0 | none in checked stages |
| Shadow K=8855 | 0 | none in checked stages |

## Literal controls and continuation

| Integer control | m | c | K | First zero stage |
| --- | ---: | ---: | ---: | ---: |
| Trivial source through 1 | 3 | 1 | 1 | 0 |
| Negative-unit source through 5 | 3 | -1 | 2 | 1 |
| Negative-unit source through 17 | 3 | -1 | 7 | 4 |
| Multiplier-five source through 13 | 5 | 1 | 3 | 4 |
| Multiplier-five source through 17 | 5 | 1 | 3 | 2 |
| Offset-five source through 19 | 3 | 5 | 3 | 3 |
| Offset-five source through 187 | 3 | 5 | 17 | 6 |
| Offset-59 source through 217 | 3 | 59 | 6 | 6 |

No floor fails on any integer control. The trivial source uses its
correct lower cutoff one and lies outside y_i>1. The negative-unit
sources have c=-1 and D<0, outside the height theorem's sign
conditions. Multiplier-five sources have positive forcing and D>0
but a different row operator and incoming digit map. They refute
any zero-exclusion claim that uses only those sign conditions.
The positive-offset sources use c=5 or c=59 in the literal residual.
Normalizing them to c=1 changes integrality; those normalized
sources are detected. Clearing denominators does not preserve
the unit condition.

The [[research/g0_cycles/shared_integer_values/weighted_thresholds/rank_lifts/evidence/_index|rerunnable
evidence]] retains all exact inputs and finite obligations.
[[theory/g0_cycles/L2182_finite_window_monotonicity/_index|L2182's
finite-window additive pointwise-monotonicity obstruction]] and
[[theory/g0_cycles/L2905_ordinary_edge_projection_obstruction/_index|L2905's
specified linear edge-feature obstruction]] do not classify this
whole-source nonlinear selection.

The local-floor failure is repaired by longer two-sided residues.
The unspecified weighting is replaced by explicit minimal lifts and
bounded threshold digits. Fixed value-preserving rounding is no
longer the only available operation. Nevertheless mixed residual
signs and the quotient invariant leave zero absorption untouched.
The [[research/g0_cycles/shared_integer_values/weighted_thresholds/rank_lifts/perron_cuts/_index|Perron and mixed-cut analysis]]
shows that the linear carry budget telescopes exactly, while two
proposed nonlinear sign rules fail on literal rational unit sources
whose four relevant rank-floor systems pass. These are scoped
failures, not a classification of all nonlinear constructions.
The remaining object is the full signed rank-prefix incidence
B=A_3*P, with B*a=(1-A_3*h0)/2 and nonnegative integer rank-gap
excesses a. An exclusion must forbid its terminal zero/one threshold
profile using the multiplier-three, positive-unit rows. The
construction and its exact tests remain available, but no such
invariant or inequality is proved.

The
[[research/g0_cycles/shared_integer_values/weighted_thresholds/rank_lifts/mixed_residual_area/_index|full mixed-residual area construction]]
retains both binary and ternary residual vectors. Its
[[theory/g0_cycles/L2602_initial_mixed_residual_area/_index|initial strictness lemma]]
uses the literal positive unit, the actual minimum and intervening ranks,
including for a hypothetical integer source. The remaining link is preventing
the first loss of strict area under refinement. Exact normalized-area
counterexamples refute both monotonicity directions, while the weaker
positivity propagation remains open.
