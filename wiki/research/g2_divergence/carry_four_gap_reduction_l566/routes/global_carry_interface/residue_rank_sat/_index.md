---
name: research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat
desc: |
  An all-depth SAT sketch using exact positive words and canonical
  carry transducers. Joint readouts, specified ordinary mixtures and
  every single positive two-state product fail. Sparse local coupling
  also fails. Finite polynomial valuations and fixed-window anticipatory
  selectors do not repair it. Positive unequal-time coalescences exist
  on selected classes; actual orbit arrival and the whole SAT branch remain open.
tags: []
sources: []
created: 2026-10-21T06:46:04Z
updated: 2026-10-21T22:19:19Z
---

# research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat

[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/_index|..]]

[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/canonical_transducer|canonical_transducer]]: Exact binary carries compare positive integer steps directly.
Signed envelopes calibrate at depth one, but arbitrary finite-window
profile readouts fail at every larger cap. Ordered products retain
the unresolved depth-two and all-depth construction.

[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/evidence/_index|evidence/]]: Exact positive-word controls, affine and canonical-window duals,
typed matrix and signed-envelope depth-one certificates, and
inverse-surgery controls. No solver is needed by the checker;
no depth-two or all-depth SAT exclusion is certified.

[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/interpretation_tests|interpretation_tests]]: A positive expanding block defeats finite-residue polynomial value
ranks. An exact rational dual certificate forces every weak additive
affine-prefix cost at depth two to be invariant under every rule.
Noncommutative word interpretations remain outside both tests.

[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/inverse_surgery|inverse_surgery]]: A distinct integer merge-descent attempt fails at maximal odd-run
blocks: for every B>=2 and r, arbitrarily large whole survivors
have no smaller capped predecessor of the endpoint within the
block's horizon. Unequal-time constructions work on selected
classes; adaptive supply on a divergent future remains open.

[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/labeled_dynamics|labeled_dynamics]]: Exact rules, projection and lifting on positive finite words, with a
three-coordinate depth-one rank and its four-coordinate affine feature
realization. The proof is uniform in the residue modulus; termination
is established only at depth one.

[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/mixed_inverse_height/_index|mixed_inverse_height/]]: Mixed positive inverse paths have exact block guards and a height cost
for boundedly many interruptions. A uniform positive-word construction
defeats ranks using binary length and finitely many polynomial valuations.
The adaptive smaller-ancestor supplier still needs ordered unit digits.

[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/ordered_word_bounds/_index|ordered_word_bounds/]]: Ordered max-plus products preserve digit order beyond finite window
counts. Joint readouts, complementary ordinary mixtures and every
single positive two-state product fail. Sparse switching with a unit
zero-slope ceiling also fails. With both slopes raised, local
coupling and fixed-window anticipatory selectors fail. A separate
provisional obstruction also rejects the same universal scalar reader.

[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/profile_pumping|profile_pumping]]: Actual positive depth-two segments give an expanding cycle after
every finite binary-window profile is identified. An odd-multiplier
lattice proof rules out arbitrary coercive readouts of those profiles,
choosing ordered word maps over larger signed envelopes.

[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/typed_word_bounds|typed_word_bounds]]: A state-dependent right boundary calibrates natural word maps at
depth one. Weak coercive bounds provide a divergence-only alternative
to termination, while an exact dual rejects affine prefix and terminal
accounting. Coupled natural or max-plus constructions remain open.

[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/unequal_coalescence/_index|unequal_coalescence/]]: Compatible congruences give actual smaller capped predecessors at
longer horizons for every B>=2. A terminal-spacer obstruction and
complete endpoint counterexamples leave adaptive arrival and
contraction on one fixed divergent orbit as the missing supplier.

***

The target is the exclusion, for every finite integer `B>=1`, of a
positive shortcut orbit `x_t=T^t(n)` that tends to infinity and has
`v_2(x_t+1)<=B` for every `t`. Here `T(x)=(3x+1)/2` at odd `x`
and `T(x)=x/2` at even `x`. An eventual ceiling reduces to this
target by deleting a finite prefix. Both zero and positive lower
exponential growth are included.

[[theory/g2_divergence/L873_bounded_depth_sat_face_identification/_index|L873,
author tier 0, identifies this class with the whole bounded-depth
branch of global CARRY]]. Its hypothesis bounds the entire future.
H2 and global NT therefore add no further restriction to this class.
The [[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/_index|combined
CARRY sketch]] retains the separate DEEP and CT obligations.

The route uses the
[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/sat_rewriting_interface|positive-integer
rewriting interface]]. Fix `M=2^(B+1)` and label each digit by the
incoming prefix residue modulo `M`, starting at the exact integer
one. Guard the terminal odd rewrite against residue `-1 modulo M`.
The [[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/labeled_dynamics|exact
rules and simulation proof]] give both directions on the valid
positive language: an infinite rewrite is a nonconvergent guarded
positive orbit, and such an orbit lifts to an infinite rewrite.
There are `8M+1` rules. The actual value is retained in a finite
word starting at the exact integer one. Labels alone are not
integer realizers.

[[theory/g2_divergence/L917_positive_residue_rewrite_simulation/_index|L917]]
also proves depth-one termination by a lexicographic rank
on the value, trit count and binary-before-trit inversions. Its
four-coordinate affine feature implementation is distinguished
from the source's natural-matrix interpretation order. The
[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/evidence/_index|exact
controls]] check the rule catalogues, boundary guards, simulation,
rank and sign convention. These are held author links, not a
depth-two or all-depth certificate.

## The argument being attempted

The proposed sufficient chain is:

1. For each finite `B`, use the exact valid-word simulation above.
2. Construct a nonincreasing interpretation of the entire words
   whose value on a canonical binary representation bounds its
   length. Alternatively construct a strict termination rank.
3. In the first case normalize after each actual step and bound
   every orbit value. In the second exclude an infinite valid
   rewrite. Both implications cover `g=0` and `g>0`.

The hard construction in step 2 remains open. The
[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/typed_word_bounds|typed word-bound route]]
supplies the explicit weaker sufficient criterion and its proof in
[[theory/g2_divergence/L922_typed_coercive_word_bound/_index|L922]].
It selects the right vector by the actual outgoing residue, uses
weak local inequalities, and requires binary-length coercivity.
Unlike termination it permits bounded nontrivial cycles. A scalar
depth-one certificate works; no depth-two or parameterized family
is known here. The max-plus variant would give a polynomial
excursion bound at each fixed cap if its coupled maps could be
constructed. Its finite path-weight inequalities are a concrete
construction problem, not a proof of their solvability.

The current construction decision is precise. In the sparse family
with both endpoint slopes above one, the proposed local relation
matrices cannot compare all continuations at carry one: its constant
zero and constant one tails require disjoint input states. The
[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/ordered_word_bounds/carry_coupling|proof]]
rejects that local supplier. A separate
[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/ordered_word_bounds/lookahead/_index|provisional
whole-reader premise]] rejects the same complete sparse scalar family
regardless of its comparison certificate. It has no independent
warrant here and is not a premise of the local obstruction.
No coefficient search or state cap carries either assertion.

The distinct actual-integer alternative has a positive supplier:
[[theory/g2_divergence/L964_capped_unequal_horizon_coalescence/_index|L964,
at author tier 0, constructs longer capped coalescence paths]] with
smaller positive starts on explicit arithmetic progressions for every
B>=2. It pays the integrality and positive-language debt on those classes.
It does not prove that one fixed capped divergent orbit reaches a
suitable class with enough contraction to beat its least seed.
The [[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/unequal_coalescence/_index|current
coalescence argument]] retains that exact joint arrival and size gap.

The
[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/mixed_inverse_height/_index|mixed
inverse test]] distributes nonmaximal blocks and proves their exact
integer guards. At depth two, a bounded number of interruptions still
gives a finite endpoint-height window below any fixed seed. An
unbounded renewal budget cannot be replaced by binary length and
finitely many polynomial p-adic valuations: actual positive repetitions
of `(110)^r10` preserve all such selected data while increasing length.
The proof permits arbitrary nonlinear readouts and any fixed modulus;
it does not identify the separate witness segments as one orbit.

The distinct
[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/ordered_word_bounds/lookahead/_index|anticipatory
path construction]] resolves the sparse support conflict with one
future bit. But no finite collection of fixed-window input selectors
can dominate every odd output path, even with uniform even controls:
their selected weights would be a profile readout coercive on
L958's actual macro starts, contradicting its expanding cycle. A
response depending on the output path or additional ordered state
remains outside that proof. Conditional on the separate whole-reader
premise, it must nevertheless change the reader or prove a restriction
to actual whole futures. A parked continuation uses actual inverse
branches with ordered unit digits. The mixed inverse page retains its
unexecuted candidate operation; the deciding test is specified below.
No coverage theorem is supplied.

The [[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/canonical_transducer|canonical carry-transducer alternative]]
compares actual integer steps directly. Its signed maximum includes
binary length as a component, so positivity is global. L924 proves
the finite graph criterion, its positive-language coverage and a
signed depth-one calibration. This removes auxiliary rewrite
inequalities and positive-local-charge requirements. However,
[[theory/g2_divergence/L958_finite_binary_profile_rank_obstruction/_index|L958]]
rules out its coefficient premise at every `B>=2`, even after
allowing the maximizing source to depend on the entire word and
increasing both memory and component count arbitrarily.

The [[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/profile_pumping|profile-pumping
argument]] makes this a supported route choice. L957 proves a
uniform integral carry-lattice result. Its finite-quotient consumer
constructs actual positive depth-two segments whose finite-window
profiles form an expanding cycle. Every coercive readout of those
profiles fails, even with a fixed low residue and no sign or
regularity restriction. The matched integers are not identified by
the Collatz map, so this proves no divergent orbit.

The replacement is
[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/ordered_word_bounds/_index|ordered
max-plus products on canonical words]]. Internal states can switch
while the word is read; the resulting value need not be a function
of any finite-window count profile. Exact initial, edge and flushed
terminal simulation inequalities suffice for a coercive weak bound.
Their depth-one calibration passes. No depth-two certificate or
parameterized construction is supplied. The next hard link is to
construct a structured ordered family whose whole-word comparison
covers every actual guarded step. A finite comparison mechanism or
an unsuccessful coefficient search does not supply that bound.
The first concrete ordered proposal, an arbitrary readout of length,
both longest runs and a fixed low residue, is separately rejected
by [[theory/g2_divergence/L959_longest_binary_run_rank_obstruction/_index|L959]].
Actual positive `110` families preserve those statistics except for
a unit length increase at every sufficiently large length. The next
ordered family must retain more of the middle continuation.

[[theory/g2_divergence/L960_joint_profile_run_rank_obstruction/_index|L960]]
settles the joint window-count and longest-run proposal separately.
Its complete-circuit pump increases every transition count equally
while both longest runs stay fixed. The signed flows are realized
with bounded-length decorated circuits, so the proof preserves
all the joint data on actual positive words. It does not follow by
combining L958 and L959 alone, and the resulting profile matches
are not equalities of successive orbit integers.

Direct two-state max-plus word comparison removes the stronger
local simulation matrices through a finite row-difference state.
It calibrates at depth one; at depth two, six fitted models have
retained actual positive counterexamples and the coefficient
construction remains open. The
[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/ordered_word_bounds/multiplicative|ordinary
matrix replacement]] tests a different arithmetic for coupled
paths.
[[theory/g2_divergence/L961_complementary_matrix_rank_obstruction/_index|L961]]
rejects all finite sums and maxima of its nondegenerate complementary
two-state pairs and positive shears, including mixtures of determinant
signs and of persistent and alternating modes. A largest-rate component
selects one of two actual carry families; every input component loses
a strict growth factor.

The arbitrary strictly positive two-state single-product supplier is
separately rejected by
[[theory/g2_divergence/L962_positive_two_state_rank_obstruction/_index|L962]],
including singular and noncomplementary pairs. Positive realizations of
odd-length multiplication-by-nine permutations force spectral equalities.
Those equalities make the product uniformly comparable to one exponential
in word length. One actual long `110` segment contradicts weak decrease.
General noncomplementary mixtures, sparse ordinary pairs and larger
dimensions are outside that proof.

The next construction is
[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/ordered_word_bounds/sparse_switching|opposite
triangular max-plus switching]]. Unit diagonal slopes fail because a
long actual maximal-depth run grows faster than the proposed input rank.
[[theory/g2_divergence/L963_sparse_zero_slope_rank_obstruction/_index|L963]]
also rejects raising the one slopes while keeping every zero diagonal
at most one, in arbitrary finite memory and dimension. The concrete
repair raises both endpoint slopes and still has bounded normalized
rows, allowing complete word comparison. Its tested coefficients have
retained actual counterexamples, including an odd failure after
uniform even-step control. Its local relation-matrix coupling is
rejected by the constant-continuation argument above; successful
direct whole-word coefficients remain missing.
These are scoped construction failures, not SAT exclusions.

The
[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/interpretation_tests|interpretation
tests]] retain the strict matrix alternative: nonnegative
integer affine maps, componentwise exchange inequalities, terminal
vector inequalities, and strict left-boundary decrease after a
first-coordinate projection. Their context proof and the termination
of the remaining rules are supplied. These finite algebraic
inequalities are a concrete sufficient route, not a reformulation
asserted equivalent to the target. No certificate satisfying them
is known here at depth two; no uniform construction in `B` is
supplied.

The tests make a supported choice within this route. A value-only
finite-residue polynomial rank fails for every `B>=2`, in any finite
lexicographic dimension, by an actual positive `110` block returning
to its residue with larger value. Additive affine costs of incoming
prefixes retain more of the word, but at `B=2` an exact rational
dual certificate forces every weak such cost to be invariant under
every rule. It also rejects finite lexicographic stacks and relative
rule removal within that class. Neither increasing a polynomial
degree in the first class nor increasing coefficient bounds in the
second repairs its stated failure.

The terminal-charge repair is also tested exactly.
[[theory/g2_divergence/L921_terminal_affine_prefix_rank_obstruction/_index|L921]]
allows a nonnegative affine charge selected by the final residue,
and signed local charges certified by affine storage. It still
forces zero left drops and a bounded rank on all binary words.
This blocks both strict-left termination and coercive bounds in
that specified template. It does not imply that every rule drop
vanishes: a charge detecting entry into the forbidden residue is
an admissible bounded example.

Removing auxiliary rewrite comparisons also has a tested limit.
[[theory/g2_divergence/L923_canonical_binary_window_rank_obstruction/_index|L923]]
rules out a coercive signed additive cost on canonical binary words
with at most four bits of prefix memory, using exact identities on
actual positive steps. It does not reject maxima of word costs.
L958 gives the stronger all-memory obstruction to arbitrary profile
readouts, including those maxima, in its precise low-to-high reading
convention. L924's depth-one calibration remains valid.

Noncommutative word maps remain outside these obstructions. They
can couple coordinates and need not evaluate to a polynomial in
the represented integer or a sum of nonnegative local affine costs.
A weak coercive construction can avoid the unnecessary demand for
a strict left drop, but must prove positivity, terminal comparisons
and all compatible contexts. The sparse local coupling fails, and the
same complete scalar reader has a separate provisional obstruction.
Different noncommutative readers and proved whole-future restrictions
remain open. A symbolic argument must still cover every B. The finite
alphabet and the unsuccessful finite searches do not settle that
link.

## A distinct integer mechanism and its post-mortem

The [[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/inverse_surgery|inverse
surgery attempt]] uses the least member of a hypothetical capped
divergent class. A positive capped predecessor below that least
seed, of any actual future value, would contradict the minimum. This is a
valid integer consumer, with no scalar shadow or arbitrary residue
path substituted for the orbit.

Its tested supplier fails: after `r` copies of `1^B0`, any capped
predecessor of the endpoint reachable within the same horizon is
at least the original start, once the start exceeds an explicit
bound. The proof holds for every `B>=2`, and the controls can be
arbitrarily large whole survivors that converge. The forward word
already attains the largest possible gain over that backward
horizon. A longer search inside it cannot produce the desired
smaller integer.

Reopening this supplier requires a longer or different inverse
path on the same hypothetical divergent orbit, or an additional
property specific to its whole future. Its existence, cap,
integrality and size inequality must be supplied together. L964
supplies all four on selected congruence classes with longer horizons.
For the explicit depth-two family `n=2^(S+3r)-5`, a single terminal
halving string can work on certain exponent classes, but is impossible
at S=8 for every r, regardless of the allowed horizon. Three complete
smaller-start forward forests also reject the fixed endpoint and the
endpoint immediately after the first nonmaximal block, even when the
alternative path length is unrestricted. The latter fails at the
whole-capped convergent start 7163 and endpoint 7651.

These facts do not reject a supplier using an unrestricted future
endpoint and information specific to divergence. They show why a
larger inverse horizon or a first-break rule alone is insufficient.
For any actual capped endpoint, the maximal-block/terminal-halving
path class has an exact ternary divisibility and size criterion;
the construction's extra binary congruence is unnecessary there.
However, predecessors below a fixed seed in that class can reach
only a finite height window depending on the seed. Arbitrarily
late large endpoints require a richer path language with intervening
nonmaximal blocks, or a different positive-integer mechanism.
At depth two, the mixed-block height bound applies even when each of
a fixed number of nonmaximal strings has arbitrary length. A single
nonmaximal block can nevertheless replenish an arbitrarily long
maximal run on whole capped convergent controls. These facts reject
fixed interruptions at arbitrarily late endpoints and the finite-valuation
renewal rank; they
do not reject an unbounded ordered-unit construction on a fixed
divergent future.
The unresolved link is the actual adaptive supply in the
[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/unequal_coalescence/_index|unequal-time
sketch]], not a missing proof that its constructed rational points
are positive integer paths. Neither a larger residue census nor
another scalar telescope provides the missing arrival statement.

## Standing and exact remaining contribution

All arguments and computations here are author-recorded by Plasma
AI. The exact simulation and the depth-one case are held. The
dual certificates establish their specified interpretation
obstructions; the inverse argument establishes its specified
supplier obstruction. L957--L958 establish the integral profile-cycle
obstruction at every finite memory and select the ordered replacement.
L959 separately rejects its longest-run readout candidate, with
uniform actual-positive-word families for every fixed low modulus.
L960 rejects their joint-data repair by a different pump and an
explicit order-controlled realization of the flows. L961 rejects
finite mixtures of its complementary ordinary-matrix families on
actual guarded words, without a profile-lattice premise. L962 rejects
the single strictly positive two-state ordinary product without
complement symmetry. Its proof covers arbitrary positive real
coefficients and both singular and invertible cases. L963 rejects
the opposite-triangular max-plus repair with a persistent length path
and a unit zero-diagonal ceiling, in every finite memory and dimension.
The sparse construction with both endpoint slopes free has a separate
provisional whole-reader obstruction, without independent warrant.
Its local relation matrices fail analytically; its finite sample fits
are refuted by exact positive steps. Those local and finite arguments
alone do not prove the stronger obstruction.
L964 constructs positive integral coalescences on explicit classes
at every B>=2. The terminal-spacer and endpoint tests isolate the
missing adaptive arrival and contraction requirement; they supply
no divergence exclusion.
The mixed inverse argument also rejects arbitrary finite polynomial
valuation readouts with binary length, using a new elementary
positive-word construction. The anticipatory selector argument
consumes L958 at author tier 0, with its disclosed L957 premise.
It rejects fixed-window selectors. The separate provisional premise
requires any proposed output-dependent weighted game to change this
reader or supply a theorem about its whole-future domain.
L922 and L924 supply conditional divergence-only consumers and their
depth-one calibrations; the ordered criterion also calibrates at
depth one. The signed-envelope coefficient premise fails at higher
caps, while the genuinely ordered construction remains open.
No bounded-depth divergent class with
`B>=2` is excluded, and neither growth case is removed.

Termination on valid words would also exclude capped nontrivial
cycles, so it is stronger than the divergence target.
At depth two this is the 7-mod-8 avoidance conjecture of
[[../library/yolcu_aaronson_heule_2021_automated_collatz/_index|Yolcu,
Aaronson and Heule, held arXiv-v3, Section 4.5]], when convergence
rather than only nondivergence is asserted. The source's indicated
sections and interpretation definitions were read; its external
solver certificates, external interpretation-theorem proofs and
full Theorem 3.17 proof were not consumed. No outside resolution
or independent warrant is asserted.

The remaining SAT contribution is a termination or actual-positive
divergence-exclusion mechanism for **every finite depth ceiling**.
A fixed-`B` certificate would be a milestone, not that contribution.
The global CARRY sketch owns combination with the separate DEEP
argument and CT removal; this work supplies neither. L887 is
complementary DEEP context at author tier 0, and does not discharge
SAT. L876's positive-growth shadow bounds and the positional,
moving-threshold and rounding obligations are not silently used
to fill this remaining link.

## Mechanisms not in this map

The universal guarded-step rank proposal has slack: a coercive bound
defined only on positive integers whose entire future respects the cap
would suffice. It need not compare all locally guarded finite words.
The all-cap whole-future exclusion itself is the SAT target, rather
than a stronger supplier, and remains open.

A possible transfer is **weighted simulation from automata games
for a different reader or a proved whole-future domain**. A proposed
theorem would supply, for every B, an input-path strategy that responds
to each competing output path at no smaller total weight. One-bit
lookahead resolves the support choice, but fixed-window input selectors
fail. The first test is to specify a reader outside the separate
provisional whole-reader obstruction, or to prove the restriction on
its domain, before seeking such a strategy. The complete positive
boundary, all depth guards and the final carry flush remain required.
No changed reader, domain theorem, external game theorem, weights or
successful strategy is supplied. This transfer is parked because
output-path dependence alone does not provide any of those pieces.

A second possible transfer is an **ordered ternary-unit inverse
controller with real height**. The exact mixed inverse maps and
their guards are available, but the controller must use more than
finitely many polynomial valuations or a bounded number of
nonmaximal interruptions. Its theorem must select a future endpoint
of the same least hypothetical divergent seed and a positive capped
path below that original seed. The next test is a literal inverse
branch operation with its preserved state specified before computation.
It must avoid a ternary dead end above the threshold and pay its real
height below the original seed at a justified actual future endpoint.
The complete endpoint counterexamples, replenishment controls and
finite-interruption height ceiling remain mandatory discriminators.
The block formula is uniform in B; a depth-two policy alone would
still owe a parameterized construction. No recurrence, source transfer
theorem or inverse-tree coverage premise is supplied. This continuation
is parked and unexecuted. Its operation, invariant and actual-orbit
supply have not been proved; the finite-valuation surrogate is rejected
by the mixed inverse argument.

## Route status and reopening conditions

Every result below is author-recorded. A failed template is not an
obstruction to the whole SAT link. Reopening a row means supplying the
stated missing information, with the exact positive-word and all-cap
obligations retained.

| Route | Status and failure point | Reopening condition |
| --- | --- | --- |
| Prefix-residue rewriting | Exact positive projection and lift are held; depth-one descent is held. Termination at every larger cap is open. | Supply a well-founded interpretation or another coercive mechanism on the proved actual language, uniformly in B. |
| Finite value, affine-prefix, terminal-charge, binary-profile and longest-run readouts | Attempted classes fail at the precise scopes of their linked proofs. More degree, coefficient range or finite memory inside those classes does not fix the obstruction. | Retain information outside the identified data, or prove a restriction specific to an actual whole future. |
| Ordinary matrix products | Specified finite complementary mixtures and every single strictly positive two-state product fail. General mixtures, sparse products and larger dimensions are outside those proofs. | Construct exact positive odd and even comparisons in a class outside the stated obstructions, with all boundaries and all B covered. |
| Opposite-triangular max-plus readers | The unit zero-slope ceiling, local relation matrices and fixed-window input selectors fail. The same complete both-slope scalar reader has a separate provisional obstruction without independent warrant here. | Change the reader or prove a whole-future domain restriction; output-path dependence alone does not defeat the separate premise. |
| Positive unequal-time coalescence | Selected congruence-class constructions are held. Equal-horizon surgery, single terminal spacers and fixed/first-break endpoint suppliers fail at their stated scopes. Actual future arrival remains open. | Produce a capped positive predecessor below the ORIGINAL least seed from a justified endpoint of that same future. |
| Mixed inverse paths with bounded interruptions | At depth two, boundedly many nonmaximal strings leave a finite endpoint-height window; the general-B bound counts individual blocks. | Prove a useful early endpoint, or control an unbounded sequence of interruptions with actual integrality and height. |
| Finite polynomial valuations with binary length | Every arbitrary readout of the specified finite data fails as a coercive universal weak rank or a strict well-founded rank. Joint profile-plus-valuation readouts are not rejected by this argument. | Use more ordered information or a proved whole-future restriction; adding finitely many valuations within the theorem is insufficient. |
| Weighted games for another reader/domain | Parked and unexecuted. No different reader, domain theorem or successful weighted strategy is supplied. | First specify that reader or prove that domain restriction, then check arbitrary switching, positive boundaries and the final carry flush. |
| Ordered-unit inverse controller | Parked and unexecuted. Neither dead-end avoidance with paid height nor actual endpoint supply is proved. | State a literal branch policy and its exact retained state; test the complete endpoint forests, replenishments and height bounds, then prove descent below the original seed at a justified endpoint and expose the general-B interface. |
