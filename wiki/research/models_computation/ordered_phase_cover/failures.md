---
name: research/models_computation/ordered_phase_cover/failures
desc: Exact failed inputs, their counterexamples, and tested repairs; no method failure is a refutation of the cycle target.
tags: []
sources: []
created: 2026-10-28T23:00:00Z
updated: 2026-10-29T14:25:53Z
---

# research/models_computation/ordered_phase_cover/failures

***

## Original-rank order and spacing

**Contiguous exponent domains from the band: false.** At h=13,M=39,
the native input points 15,17,19 have exponents 1,2,1 and images 23,13,29,
all within the same interval. This is a local configuration, not a cycle.
The exact cover retains interleaving; removing it would require a theorem
using full closure.

**A bounded number of pieces from rational band data: false.**
L10996 constructs exponentially many complete rational profiles in M<3h,
whereas a bounded number of translation pieces gives only polynomially many
words. This says nothing by itself about extra ordinary arithmetic.
The repair carries every piece and one weighted subset J instead of imposing
a fixed number of blocks.

**Identifying compressed jump numerators with integer gap-chain factors:
false.** For (1,1,3) the original rational gap chain has factor 3/5 while a
jump compression gives -13/5. Thus a bound on chain lengths is not a bound
on every jump-free temporal window. L11002 retains its exact necessary
scope. Sparse fixed jump counts above two are not all closed by it.

**Range bounds reversed into coefficient bounds: invalid.** A lower bound
on a log-walk range from log_2(M/h) cannot give an upper bound on its
exponential. The single-interval proof uses the effective irrationality
measure directly and avoids such an inversion.

## Full conductor and signed relations

**Ignoring the varying lift weights: false.** The complete band word
(1,1,2,1,3,1,1,3) has D=1631 and gcd(D,C)=7. Its mechanical effective word
cannot be substituted for its weighted unit input. L10997 excludes its full
single-interval class by proper denominator, without claiming gcd one.

**One noncoprime Abel filter preserves gcd: false.** The length-32 word in
L10999 has original gcd one but first-filter gcd five. Keeping both correlated
filters restores the exact gcd, including all conductor prime powers.
Their sizes remain unbounded here.

**Unscaled pair failures rule out all scaled pairs: false.** On the retained
prime word, C_21-4C_233 has v_2=0,v_3=8 and radix-free magnitude below D.
The mandatory words still defeat all unscaled pair tests. The scope of the
pair obstruction must not be enlarged to every dyadic or mixed-radix filter.

**Repeated fixed Abel differences suffice on the mandatory words: failed
first test.** For (Y-1)^dP, d=1,...,4, neither mandatory word gives a strict
nonzero denominator certificate. At d=2 their radix-free ratios exceed
21 and 1 respectively. This is a failure of those four filters, not all
higher-order or adaptive filters. Explicit integer-kernel filters detect
both words in L11000.

**A universal three-phase separator on complete rational words: false.**
All 4,728,720 signed second differences of the retained 306-phase correlation
word have radix-free magnitude above D. A difference of its adjacent gaps
is below D. This repair does not supply an ordinary-cycle theorem.

**Adjacent-gap or length-two interval separators suffice: false.** The
retained 15601-phase word survives their exhaustive exact tests. Two intervals
of lengths two and three detect it. The adaptive-length mechanism is live,
with the missing uniform existence or zero/descent alternative explicit.
No all-triples census for that longer word is claimed.

## Cancellation kernels

**Nonzero spatial product implies nonzero integer compression: false.**
At (r,A)=(17,27), P=sum Y^q and
Q=2(1-Y)(2-3Y^10) give QP=2-3Y^10 in Y^17=1/2, yet its compressed
integer is 2*3-3*2=0. This Q is not in the restricted signed-subset class;
it does not refute the missing restricted nonvanishing statement.
The repair works in the quotient by the zero-compression subspace.

**A cleared rational basis exhausts the integer kernel: unproved and false
in general.** Clearing each basis vector separately can miss a finite-index
part of the lattice. Failure of such a basis search is not a lower bound on
all integer filters. The exact embedding construction in the sketch finds
small valid filters for both mandatory words, with their coefficients retained.
No saturation or lattice-reduction guarantee is presumed.

**Counting small signed filters supplies a contradiction: open.** L11001
proves that a hypothetical large-period ordinary band source would force all
its counted short collisions into the zero functional. It does not contradict
that zero family. Showing one nonzero image, or deriving a smaller ordinary
unit cycle from the whole family, is the remaining input. The restricted
first test has no zero among 10719 collisions; this is not a proof.

## Sign-constrained repairs

**Positive feasibility controls integer coefficient cost: false.**
The retained rational-vertex filters cancel their windows and have positive
cumulative vectors, but some have such large odd denominator-clearing
cost that the compressed integer exceeds D. The replay reconstructs all
39 retained candidates and their exact outcomes. Selected candidates
failing this cost bound do not prove infeasibility for other vectors.
A bounded integer repair gives indicator antiderivatives at windows
12 and 24 on a dense band source. A constant-background repair has
R coefficients from zero to three, l1(R)=298 and 24 cancelled times.
Both mandatory words also have explicit positive integer certificates.

**Changing the window cut repairs real positive feasibility: false.**
Twisted positive shifts transport any cancelled window to any other cut.
[[theory/models_computation/ordered_phase_cover/L11006_positive_filter_window_obstruction/_index|L11006]]
proves the equivalence and gives an exact r=17,A=27,J={2,4,7}
profile with maximum seven cancelled times. A strict dual forbids eight
at every cut. A second retained profile J={2,3,7,8} has a strict
ten-time dual. Both are complete proper-denominator words; neither
refutes an ordinary-source-only assertion.

**Bounded-entry counting forces an ordered collision: false.**
For j=0,...,15 take the four-vector whose ith entry is twice one plus
the ith binary digit of j, namely 2+2*bit_i(j). The 120 two-element
subsets have 65 sum patterns and 100 colliding unordered pairs. Equal
patterns force equal sums of indices, so no distinct colliding pair is
coordinatewise comparable in sorted order. The exact replay checks all.
For r=2^n the same construction has n bit rows, padded by constant rows
to L=10(n+1). It retains the index sum even for 128-element subsets,
so the large counting parameters do not fix the implication. This is
an abstract bounded-entry matrix, not a realized twisted convolution
matrix. A repair must use the actual common lift set and shift structure.

**Actual fixed rank order is needed for every coprime nonvanishing proof:
false.** The Green numerator identity in
[[theory/models_computation/ordered_phase_cover/L11007_green_numerator_nonvanishing/_index|L11007]]
uses bijective arithmetic coordinates while retaining the complete native
word. The 13-phase word with twelve ones followed by nine has actual
nonidentity rank order; its two-term filter still has positive Green
numerator and a strict certificate. This removes an order prerequisite
from nonvanishing, without asserting commuting actual successors or
a useful all-height coefficient bound.

**Nonnegative Green numerator is necessary for nonzero compression:
false.** On the exact 17-phase obstruction, the retained integer Q has
l1 norm 102717, forces H_0=29965/4 and zero elsewhere, and gives
a mixed-sign TQ. This disproves necessity alone. A uniform inverse-filter
size theorem is not inferred from the one-pulse calculation.

**Filtered positivity and denominator clearing produce an ordinary unit
cycle: false without further input.** The rational 19/5 profile has
ordered normalized gaps (7,11,13)/10. Their cleared temporal vector
(7,13,11) is positive and odd, but its effective exponents (1,2,2)
give forcing (5,5,-5). The original unit input is lost. No descent from
a hypothetical ordinary source has been constructed here.

## Local rank and coefficient cost

Global mod-three invertibility is false at the rational (1,1,3) word:
P=(Y+1)^2 modulo three while Y^3+1=(Y+1)^3. The
[[theory/models_computation/ordered_phase_cover/L11010_exact_window_images/_index|local
rank and exact-image theorem]] repairs the unnecessary premise and
also avoids the false inference from kernel saturation alone.

The [[theory/models_computation/ordered_phase_cover/L11011_bounded_entry_lift_costs/_index|positive
bounded-entry cascade]] refutes a cost inference from independent
row-divisibility images alone: its endpoint two requires norm 2*3^(L-1).
The [[theory/models_computation/ordered_phase_cover/L11012_signed_spatial_separation/_index|common-J
separation]] rules out a long literal cascade in actual band rows,
but is not a bound on integer row operations. That remains the next
unproved input. Its one-layer support assertion is false at the
explicit negative below-diagonal coefficients of both wider witnesses.

Valuation counts require exact dyadic clearing. Clipping levels above
two to zero invalidates the mandatory-word ladder data. The
[[research/models_computation/ordered_phase_cover/nonzero_lifts|exact
nonzero-lift account]] supplies the correct scales, counts, native controls
and the fixed-exponent limitation on the inverse-concentration proposal.

## Post-mortem and next link

Sparse and periodic filters close particular lift patterns. Positive
ordered gaps and Green sign supply sufficient nonvanishing; fixed-cut
valuation endpoints supply another condition without a cone. Exact
window images prove that a prescribed nonzero endpoint is attainable.
Short counting vectors and cheap attainable endpoints are still separate
objects. The generic cascade shows why those facts do not by themselves
give one cheap endpoint lift.

One continuing construction uses the full common-J signed equations and
their proved spatial separation to control the cost of integer combinations.
Another uses the correlated native residue cover described below.
Both are first-tested and unrefuted in the band, with their quantitative
gaps explicit. The restricted signed nonzero quotient, smaller periods,
arbitrary heights, noncoprime compression and valid ordinary unit descent
remain open. No failure of a particular filter or cone refutes the
complete cycle-exclusion target.


## Common-integer cover consumers

**Zero phase difference proves nonintegrality: false.** The word (2,2)
has D=7,C=(7,7) and is an integral repeated terminal profile. L11014's
prefix-separation exclusion requires distinct phases. Repeated-rank
languages also need care: at r=3,n=3 the relaxed automaton counts eight
prefixes while one common cyclic J gives six. Its count is an upper bound.

**Interval plus coefficient gcd suffices: false.** At (r,A)=(5,8),
D=13,C_*=319 and coefficients (36,32), relaxed h=23 passes the common
interval and modulus four. The required target 20 is not a binary subset
sum. L11017 repairs this by exact descending native digits and the full
final remainder, keeping the same h and conductor.

**A shallow common residue span forces original integrality: false.**
For the 19/5 profile, modulus eight gives residues (7,3,5), the same
cyclic real order, and span four below the phase spread six. L11016
proves equivalence only at its stated larger modulus using one common
unit-affine translation. Both long witnesses fail that repaired test;
no universal nonterminal-word failure is proved.

**Uniform finite prefix or end-choice depth: false.** L11018 constructs
arbitrarily long actual ordinary prefixes confined to the band and proves
that every fixed number of common end choices can retain multiple odd
integer candidates. Its finite tests use the same integer at both ends.
The unresolved middle prevents these from being cycles. L11017's
height-dependent depth and full digit completion survive this obstruction.
The remaining input is a uniform completion conflict, not fixed depth.

**Finite-ratio entropy stops at ratio eight: false.** Positive native
letters improve the free-label count. L11019 and the
[[research/models_computation/ordered_phase_cover/languages|language argument]]
retain that correlation. The resulting necessary height growth for any
fixed finite ratio has constants depending on the ratio and does not
supply an arbitrary-height ordinary-source consumer.

## Native residue-window counts

**An unspecified asymptotic saving closes the whole band: unproved.**
A count C*B^theta with theta<1/14.3 and the qualified published height
bound give eventual exclusion, but an unspecified C gives no overlap
with the retained finite range. The explicit open statement
[[theory/models_computation/ordered_phase_cover/L11024_uniform_native_joint_count/_index|L11024]]
repairs the logical composition: its constant 2^4096 and exponent 1/16
would give r<2^38560, below q_35227. The count premise remains open.

**Existentially deep clearing is a separate quantitative advance: false
as an inference.**
[[theory/models_computation/ordered_phase_cover/L11021_good_cell_basin/_index|L11021]]
shows that in a coprime good cell, survival of a fixed positive odd
integer at arbitrary depths forces an eventual ordinary band cycle.
Band exclusion itself would therefore clear every finite interval at
some depth. The repair asks for the fixed depths of
[[theory/models_computation/ordered_phase_cover/L11020_native_two_end_cover/_index|L11020]],
not an unspecified depth.

**Unweighted truncated L2 sums count nearby pairs: false.** The
Dirichlet kernel at Q=8,K=1,separation four is -1. Fejer positivity
does not turn it into a sharp pair count. The exact valuation packing
bound still has the old exponent t/A. The floating absolute-Fourier
first test is unfavorable but is not a refutation of every L1 estimate.
The tested repair retains the signed interval anchor and joins both
native residue directions on the same integer, rank and level.

**Independent rank and level choices preserve the native join: false.**
At (17,27), the independent join contains 107 and 281, but their
forward/backward level or rank tags disagree. The correlated join is
empty. Counts of independent end realizers cannot represent a source.

**Every native endpoint join is empty: false outside the stated good
cells.** At (13,21), h=11 passes both native endpoints and the real
residual interval; full binary completion rejects it. The exact
inequality 2^(rA-1)>3^(r^2) shows this cell is not good. It leaves the
remaining-good-cell count open.

**The original anchor and pure-prime units can be discarded: false.**
Changing C_* to D*h_0 creates the all-zero realization at a prescribed
integer h_0. Even with native valuations, reciprocal product -1/54 and
arbitrarily close real weights,
[[theory/models_computation/ordered_phase_cover/L11023_reciprocal_weight_relaxation/_index|L11023]]
constructs at least W^(1/8)/2 joined points in one W-window, refuting
the relaxed 1/16 count. The construction introduces primes other than
two and three. The exact native coefficient and unit-anchor problem
survives; the relaxation is what fails.

**The finite native residue sets are real multiplication-invariant:
false.** Odd binary residues leave their set after multiplication by
two, and ternary units leave after multiplication by three. The direct
identification with the inspected published real-set intersection
theorem fails. An invariant enlargement with adequate dimension and
uniform effective constants has not been constructed; the theorem is
not a premise. This does not refute every possible enlargement.

**Positive forcing can be dropped from an arbitrary-depth strip count:
unjustified.** At fixed h its accumulated drift is linear. The safe
[[theory/models_computation/ordered_phase_cover/L11022_stopping_subset_language/_index|stopping-subset repair]]
has an exact entropy deficit without a height bound, but universal
eventual integer avoidance of that enlarged language is full Collatz.
It supplies neither the present anchored-window estimate nor an
arbitrary-height cycle consumer.

The [[research/models_computation/ordered_phase_cover/residue_windows|complete
native-window account]] retains the numerical domains, original controls,
all-phase denominator tests and the first-tested repair: use exact
native coefficients, one unit anchor and simultaneous phase correlation
to prove a fixed-depth count or a full completion conflict. Its required
uniform estimate remains unproved. No listed failure refutes L526.

## Native returns, norms and joint clusters

**A smaller selected phase set is a smaller ordinary cycle: false as an
inference.** Exact returns keep offsets c_arc and multipliers 3^tau.
[[theory/models_computation/ordered_phase_cover/L11026_affine_return_monodromy/_index|L11026]]
proves that even phase-dependent affine intertwining with k ordinary
branches requires k=r. Grouping the native band series by returns
preserves its free-bit cube at fixed depth. A different genuine
ordinary construction, or a useful correlated-offset bound, remains open.

**The cyclic rank-norm boundary needs no extra exponent: false.**
At word (1,2,2), K=-1/2 and the odd norm is 1, whereas the formula
without the boundary increment gives 1/8. The exact
[[theory/models_computation/ordered_phase_cover/L11025_full_conductor_norm_divisors/_index|norm theorem]]
uses max(m_(r-1)+1,m_0). Its upper bound with that increment is vacuous
at the stated tall-level threshold; no all-height estimate is obtained.

**Three intervals always make the band norm smaller than D: false for
complete rational profiles.** At (306,485), intervals [7,42),[51,93),
[135,179) give floor(|R|/D)=611504023 and original gcd one.
The literal full word and all cyclic numerators are retained.
D does not divide R, so the divisor filter itself survives. This
does not refute a statement additionally restricted to ordinary sources.

**Separate prime-adic residue counts force the sixteenth-root joint
bound: false.** The base-216 countermodel in
[[theory/models_computation/ordered_phase_cover/L11029_separate_residue_counts/_index|L11029]]
violates every fixed proposed constant. It does not have the native
unit coefficients or original cyclic anchor.

**Every nontrivial native cluster has a joint one-bit pair: false for
translated windows.** At (41,65), q=39,s_0=0, native CRT integers
1230689 and 1232491 differ by 1802<=W=2009 but differ in three bits
at each end. The full-support repair of
[[theory/models_computation/ordered_phase_cover/L11028_native_support_spacing/_index|L11028]]
pays H=8957952 for this pair. Generic cardinality also forces neither
a coordinate edge nor an additive parallelogram. The stronger
original-anchor large-cluster estimate remains open, not refuted.

**A coefficient-one mean shell bound suffices: false.** At (17,27),
the second shell has three pairs, exceeding 1536*497/(512*729).
The [[theory/models_computation/ordered_phase_cover/L11027_positive_crt_majorant/_index|positive CRT majorant]]
retains an exact shell sum and gives finite certificates, but requires
a uniform native discrepancy estimate. Likewise a generic square-root
Fourier substitution is insufficient, not a theorem against all
frequency-dependent estimates. The original-anchor, pure-prime,
multi-bit repair remains live at this precise missing input.

## Shell induction and its repair

**Monotonicity of U along upper convergents: false.**
[[theory/models_computation/ordered_phase_cover/L11031_nonmonotone_shell_certificates/_index|The exact counterexample]]
has U(15601,24727)<37720/10^6 but U(79335,125743)>50383/10^6.
These are consecutive upper convergents. Several semiconvergent
steps also increase. Lower approximants with D<0 cannot use the
positive source anchor. An unspecified partial-quotient factor
supplies no contraction theorem.

**Band cardinalities extend unchanged to larger level alphabets:
false for the enlarged language.** At mechanical base (190537,301994),
16 positive native edges, levels [-1,1] and both end levels zero,
there are 100629 paths at total valuation 25, exceeding
4*2^(3*25/7). These are prefixes, not ordinary cyclic sources.
Actual common integer height and complete order must supply a repair.

**Every zero-shell pair is an ordinary source phase: false.**
At (94,149), four tags give one integer, 6011. Its actual successor
9017 exceeds the original upper phase bound 7258. Shared-height
propagation removes it. This does not prove universal completion
failure at a controlled depth.

The [[research/models_computation/ordered_phase_cover/shell_envelopes|tested repair]]
retains the open native shell envelope H8 and its proved conditional
consumer. The exact first tests do not refute H8. The multi-bit
discrepancy input, arbitrary-height and noncoprime consumers, and
ordinary descent remain open.
