---
name: research/models_computation/ordered_phase_cover/sketch
desc: Full ordered-phase cycle-exclusion argument, native correlated residue covers and the remaining uniform count, nonzero-filter and ordinary-descent consumers.
tags: []
sources: []
created: 2026-10-28T23:00:00Z
updated: 2026-12-24T10:51:36Z
---

# research/models_computation/ordered_phase_cover/sketch

***

## Target and implication

Suppose a primitive nonterminal positive ordinary odd cycle exists. Choose
one with least maximum M; write h for its minimum, r for its period,
a_i>=1 for its native exponents, A=sum a_i, D=2^A-3^r and x_i=C_i/D.
The complete target is
[[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|no nontrivial positive cycles]].
The terminal phase one is excluded, so h>=3. Multiplying the complete
native equations gives 3^r<2^A<2^(7r/4), hence r<A<7r/4.

A universal consumer must prove D does not divide C_0, or construct a
positive ordinary unit-input cycle with strictly smaller maximum. Every
target phase of a constructed cycle must be an odd integer satisfying its
native successor equation. No such descent is built here.

Full Collatz implies the no-nonterminal-cycle target; the latter alone
leaves divergent orbits unresolved. This is the periodic-orbit obstruction
in [[../library/lagarias_1985_generalizations/_index|Lagarias's published
1985 survey]], pp. 4--5, [DOI](https://doi.org/10.2307/2322189).
The original publication supplies that pagination. No implication from
the restricted results here to a different recognized open problem is
known. No divergence or additional positive block-language exclusion is
claimed.

## Links held and missing

1. **Original source and complete order: proved.** Retain all C_i and D,
   with 2^(a_i)C_(i+1)=3C_i+D and invariant gcd(D,C_i). The complete
   original phase vector is sorted once. Fixed-exponent subsequences are
   increasing but can interleave. The exact shuffle and even-gap chains of
   [[theory/models_computation/ordered_phase_cover/L11002_ordinary_gap_chains/_index|L11002]]
   retain signed phase correlations, without bounding the number of pieces.
2. **Every-source dyadic cover: proved.**
   [[theory/models_computation/ordered_phase_cover/L10995_dyadic_successor_cover/_index|L10995]]
   gives scale labels, effective letters 1,2 and successor R_(A-r)
   composed with the exact permutation from u-order to 3u+2^(-k) order.
   The original unit injection becomes the specific input 2^(-k), never
   arbitrary forcing. The extra permutation is the identity for M<8h;
   good rational cells give another sufficient fixed-order condition.
3. **Narrow range: proved.**
   [[theory/models_computation/ordered_phase_cover/L10998_twisted_jump_restrictions/_index|L10998]]
   excludes M<=2h+1 by ordinary odd spacing, fixed rank shift and the
   mechanical gcd identity. It also excludes exactly two twisted level
   jumps in positive coprime words r<A<2r. Neither conclusion bounds
   arbitrary sources' range or their number of jumps.
4. **Several-block band object: proved.**
   [[theory/models_computation/ordered_phase_cover/L10996_band_three_lift_sets/_index|L10996]]
   represents every ordinary M<=3h+1 source by one correlated subset
   J of {1,...,A-r-1}, its complete native word, and P_q=1-1_J(q)/2.
   The endpoint polynomial F_J=2(1-Y)P retains the full gcd(D,C_0).
   Empty, single-interval, two-interval and entire odd/even-rank patterns
   are excluded by the mechanical identity,
   [[theory/models_computation/ordered_phase_cover/L10997_one_interval_exclusion/_index|L10997]],
   [[theory/models_computation/ordered_phase_cover/L11003_sparse_endpoint_exclusion/_index|L11003]]
   and [[theory/models_computation/ordered_phase_cover/L11005_period_two_lift_exclusion/_index|L11005]].
   The latter also covers dense patterns with linearly many runs. Their
   infinite tails retain the qualified published Rhin premise.
   In each coprime cell with r<A<2r and D>0, the single-interval words
   are, up to rotation, exactly the positive words with three level
   jumps, by
   [[theory/models_computation/ordered_phase_cover/L15012_three_jump_words_are_single_lift_words/_index|L15012 (tier 0, author-recorded)]].
5. **Nonvanishing for useful sign classes: proved.**
   [[theory/models_computation/ordered_phase_cover/L11004_positive_gap_filters/_index|L11004]]
   proves it for positive cumulative filters from the actual ordered
   gaps. The broader
   [[theory/models_computation/ordered_phase_cover/L11007_green_numerator_nonvanishing/_index|L11007]]
   proves it whenever the full Green numerator TQ is nonnegative and
   nonzero. This exact arithmetic-coordinate identity works at every
   height for coprime (r,A), even when actual successor ranks are not
   a fixed shift. It does not change the actual order or invent a
   commuting successor for that order.
6. **Uniform nonzero short filter: open [GAP 1a].**
   [[theory/models_computation/ordered_phase_cover/L11009_nonzero_filter_consumers/_index|L11009]]
   needs only nonzero compression, cancellation and cost; Green sign is
   sufficient but unnecessary. Its linear-norm consumer applies at r>=2^25.
   [[theory/models_computation/ordered_phase_cover/L11010_exact_window_images/_index|L11010]]
   proves exact prescribed window images and a unit endpoint, with no
   norm bound. [[theory/models_computation/ordered_phase_cover/L11013_short_collision_fibers/_index|L11013]]
   separately gives signed balanced norm-512 cancellation at r>=2^15;
   ordinary closure forces all such collisions to compress to zero.
   The simultaneous small nonzero vector remains unproved.
   [[theory/models_computation/ordered_phase_cover/L11011_bounded_entry_lift_costs/_index|L11011]]
   refutes a generic cost inference; the actual signed separation of
   [[theory/models_computation/ordered_phase_cover/L11012_signed_spatial_separation/_index|L11012]]
   is a proved distinction whose control of integer combinations is open.
7. **Wider costs and noncoprime words: open [GAP 2].** Fixed-order
   sources with levels at most K have a coefficient-weighted sparse
   boundary criterion from L11004, but arbitrary K has no useful
   universal cost bound. For gcd(r,A)>1, the two coupled filters in
   [[theory/models_computation/ordered_phase_cover/L10999_coupled_conductor_filters/_index|L10999]]
   preserve the full gcd; their universal size and nonvanishing consumers
   remain open. The coprime Green identity alone settles neither issue.
8. **Universal ordinary consumer: open [GAP 3].** Combine the missing
   unbounded-period band construction, all heights and noncoprime
   cases, or construct the full ordinary unit descent. This entire
   residual is equivalent to the cycle target after the held covers.
   The filter-existence subproblem is not claimed equivalent or strictly
   weaker by independent review. No K standing is claimed.

## Complete common-integer covers

The [[research/models_computation/ordered_phase_cover/integer_covers|integer-cover construction]] retains one
common h, every unresolved level bit and the full original numerator.
[[theory/models_computation/ordered_phase_cover/L11017_common_level_covers/_index|L11017]] gives exact digit
completion and a growing-depth cost bound. It excludes the stated large
band cells and complete one-level neighborhoods of both long witnesses.
These are actual common-word covers, not independent branch counts.
Uniform emptiness for every surviving band cell remains open, followed
by a useful cover for every wider and noncoprime source.

[[theory/models_computation/ordered_phase_cover/L11015_finite_band_exclusion/_index|L11015]] supplies the separate
finite band milestone through q_35227 using the ordinary language/height
consumer of [[theory/models_computation/ordered_phase_cover/L11014_native_prefix_language_bounds/_index|L11014]].
It reduces the band residual to larger upper convergents, with an exact
necessary next-partial-quotient inequality. It uses no irrationality
measure and does not close the unbounded tail.

[[theory/models_computation/ordered_phase_cover/L11016_common_residue_lifts/_index|L11016]] supplies an equivalent
common-residue consumer at arbitrary height, without a proved universal
failure of that consumer. [[theory/models_computation/ordered_phase_cover/L11018_uniform_depth_obstructions/_index|L11018]]
shows why fixed prefix depth or a fixed number of end choices is
insufficient. Growing depth with full forced-digit completion survives
its first tests. The [[research/models_computation/ordered_phase_cover/languages|positive-edge language
argument]] gives additional finite-ratio restrictions without resolving
full conductor divisibility or a source-dependent unbounded ratio.

The [[research/models_computation/ordered_phase_cover/nonzero_lifts|prescribed nonzero-lift route]] remains
an alternative at GAP 1a: exact row images give a nonzero endpoint without
a useful coefficient bound. Signed spatial separation distinguishes the
actual band matrices from the generic exponential cascade, but has not
bounded integer row combinations. Fixed-cardinality short collisions
still compress to zero under ordinary closure. A common-level conflict
has not been converted into a cheap nonzero original filter. The
positive-gap/Green constructions and adaptive signed original-rank
interval comparisons retain their separately stated sufficient scope.

## Next construction: one native integer at both ends

9. **Native correlated cover: proved.**
   [[theory/models_computation/ordered_phase_cover/L11020_native_two_end_cover/_index|L11020]]
   retains the full unit numerator at both valuation ends, and constructs
   a phase cover using the same integer, starting rank and level in its
   binary and ternary residues. Its powers are the first native powers
   above B=3h_hi+1. Every hypothetical band source satisfies
   r<=|J(r,A)|. The reflected coefficients have an exact pure-prime
   product, and a paired decoder uniquely completes or rejects each h.
   Five tested all-phase joins are empty. These are tests of the
   construction within the already excluded finite range, not a uniform
   count or an extension of that range.
10. **Fixed-depth count: open [GAP 1b].**
    [[theory/models_computation/ordered_phase_cover/L11024_uniform_native_joint_count/_index|L11024]]
    proposes |J(r,A)|<=2^4096 B^(1/16) for every remaining good band
    cell. Its conditional consumer gives r<2^38560 under qualified L328,
    below the retained finite cutoff q_35227>2^59000. No bound of this
    strength is proved. An unspecified asymptotic constant would leave
    a finite-overlap gap; an unspecified arbitrarily deep residue modulus
    would lose the quantitative requirement altogether.
11. **Limits of relaxed counts: proved, with exact scope.**
    [[theory/models_computation/ordered_phase_cover/L11021_good_cell_basin/_index|L11021]]
    shows why eventual survival in one good cell already leads to an
    ordinary band cycle. Its converse means existential-depth clearing
    follows from band exclusion and is not an independent count gain.
    [[theory/models_computation/ordered_phase_cover/L11023_reciprocal_weight_relaxation/_index|L11023]]
    refutes a count based only on valuations, reciprocal products and
    nearby real weights. The exact native prime factors, unit anchor and
    rank correlation remain additional structure, and the native count
    is unrefuted.
12. **Unbounded-height language: proved construction, open consumer.**
    [[theory/models_computation/ordered_phase_cover/L11022_stopping_subset_language/_index|L11022]]
    gives a safe stopping-subset language with no bounded alphabet or
    height ratio. Its density deficit does not control a particular
    real window. Universal eventual avoidance of this enlarged language
    is equivalent to full Collatz. It therefore does not replace GAP 2
    with a weaker cycle statement: the full word, conductor, order and
    source correlations must be restored.

The [[research/models_computation/ordered_phase_cover/residue_windows|native window account]]
records the exact first tests and failed shortcuts. The next move is a
uniform native completion or fixed-depth count using the original anchor
and pure-prime coefficients; a larger census cannot supply that input.
No outcome here bounds all heights, treats all noncoprime conductors,
or constructs the smaller ordinary unit cycle required by GAP 3.

## Norm, return and joint-majorant refinements

13. **Full-conductor norms: proved necessary conditions.**
    [[theory/models_computation/ordered_phase_cover/L11025_full_conductor_norm_divisors/_index|L11025]]
    retains the original gcd as a divisor of a nonzero band norm and
    of the odd part of a general coprime rank-field norm. The general
    valuation includes the cyclic-boundary increment. A complete
    three-interval rational band profile has norm larger than D,
    refuting a uniform size shortcut without refuting divisibility.
14. **Return-induced ordinary descent: unavailable.**
    [[theory/models_computation/ordered_phase_cover/L11026_affine_return_monodromy/_index|L11026]]
    preserves the complete word through selected-phase returns, but
    the slope product forbids affine intertwining with fewer ordinary
    odd steps. Band return grouping at fixed native depth keeps the
    same residue cubes. Correlated return offsets have no new
    quantitative consumer, and a different nonlinear descent is open.
15. **Positive joint majorant: proved, uniform estimate open [GAP 1b].**
    [[theory/models_computation/ordered_phase_cover/L11027_positive_crt_majorant/_index|L11027]]
    gives |J|<=E<=U for an original-anchor positive CRT kernel and
    its exact rational shell certificate. Four native cells pass the
    first test U<r, within the already excluded finite range. A
    uniform estimate strong enough for the L11024 tail is not proved.
16. **Native support spacing: proved, extraction and span control open.**
    [[theory/models_computation/ordered_phase_cover/L11028_native_support_spacing/_index|L11028]]
    uses exact pure-prime units to separate single-bit pairs and
    extends to arbitrary supports with an explicit span factor H.
    Translated native clusters refute automatic single-bit extraction.
    [[theory/models_computation/ordered_phase_cover/L11029_separate_residue_counts/_index|L11029]]
    separately refutes count-only dimension inputs. The native
    multi-bit original-anchor estimate survives these obstructions
    but remains unproved.

The [[research/models_computation/ordered_phase_cover/joint_majorants|joint-majorant account]]
states the exact tests, the exact scope of Fourier shortcuts, and
the support-span loss. No new finite exclusion lies beyond L11015.
This leaves GAP 1a, GAP 1b, GAP 2 and GAP 3 explicit; none of these
refinements alone proves L526 or any divergence exclusion.

17. **Shell-envelope consumer: proved conditionally [GAP 1b].**
    [[theory/models_computation/ordered_phase_cover/L11030_shell_envelope_consumer/_index|L11030]]
    proves that the original-anchor per-class estimate
    N_c,j<=8(1+P_c(T_j+1)/Q) implies E<=U<2^20 B^(1/16).
    The estimate itself, H8, is open. All classes and shells in 16
    tested cells satisfy it, inside the known finite range.
18. **Monotonic shell induction: false.**
    [[theory/models_computation/ordered_phase_cover/L11031_nonmonotone_shell_certificates/_index|L11031]]
    gives an increase between consecutive upper convergents. The
    [[research/models_computation/ordered_phase_cover/shell_envelopes|envelope repair]]
    allows fluctuations, with a proved consumer and an unpaid native
    discrepancy input. Shared height rejects the sole joined integer
    at (94,149), but no uniform completion theorem follows.

The direct extension of the band's cardinality estimate to a larger
level alphabet fails even with positive native edges. Actual common
integer phases and successor order must supply additional restrictions
before this approach can address GAP 2. Neither H8 nor its consumer
supplies a noncoprime treatment or ordinary unit descent for GAP 3.

## Exact two-end propagation in the band

For fixed (r,A), the complete numerator bounds h<=C_base/D. For each
positive odd h, forward propagation uses the actual v_2(3x+1) and
k_next=k+b-a. Backward propagation tries k_previous in {0,1}; its
two consecutive proposed exponents allow at most one modulo-three
integral predecessor. Both directions enforce one odd integer vector,
its scales, every target phase, and M<=3h+1.

| Cell | Maximum h | Odd starts | Longest forward prefix | Longest backward prefix | Longest prefix at both ends |
| --- | ---: | ---: | ---: | ---: | ---: |
| (5,8) | 24 | 11 | 3 | 4 | 2 |
| (17,27) | 108 | 53 | 7 | 6 | 3 |
| (41,65) | 867 | 433 | 11 | 8 | 4 |
| (306,485) | 72058 | 36028 | 16 | 15 | 7 |

The exact replay exhausts these cells and finds no closure. A uniform
incompatibility theorem is open; a larger census alone is not its construction.

## Integrality and controls

The original system is (Lx)_i=2^(a_i)x_(i+1)-3x_i=1. It needs
one positive odd integer vector L^(-1)1. All coordinate changes retain
that specific input and every cyclic numerator. A denominator-many
input, independent realizers, a rational floor or a formal 2-adic word
cannot replace it. Full D/gcd(D,C_i) is invariant under phase change.

The [[research/models_computation/ordered_phase_cover/evidence/_index|native
control replay]] keeps both 3x-1 cycles, both 5x+1 cycles, the terminal
unit phase, rational 19/5 and noncoprime rational 5/7 distinct. The two
306-phase proper-denominator witnesses remain complete rational words.
Positive 3x+1 enters the ordinary slope and ordering bounds, D>0, the
unit input and the 2-versus-3 size estimate. The algebraic Green identity
also works for the native controls and does not falsely exclude them.
