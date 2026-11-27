---
name: research/g0_cycles/coupled_height_excursions
desc: "A coupled selector with exact height-strip transport, boundary-pair order gaps, macro exclusions and forcing controls; ordinary unit-source occupancy remains open."
tags: []
sources: []
created: 2026-10-26T06:48:30Z
updated: 2026-10-27T00:50:57Z
---

# research/g0_cycles/coupled_height_excursions

[[research/g0_cycles/_index|..]]

[[research/g0_cycles/coupled_height_excursions/context_spacing|context_spacing]]: Sparse contexts exclude polynomially bounded relative spread; literal-cut reductions retain the conductor unless they change the cross-difference core.

[[research/g0_cycles/coupled_height_excursions/diagnostics|diagnostics]]: Exact controls, scoped local failures, the integer repair through zero and the remaining source-closure interface.

[[research/g0_cycles/coupled_height_excursions/evidence/_index|evidence/]]: Exact coupled-height claim checks, integer zero-return evidence, full-conductor macro tests and positive letter-transfer controls.

[[research/g0_cycles/coupled_height_excursions/excursion_reductions|excursion_reductions]]: Long separated contexts exclude a large-excursion class without powers; bounded edits and coordinated swaps expose the remaining ordinary supplier.

[[research/g0_cycles/coupled_height_excursions/half_cell_occupancy|half_cell_occupancy]]: The selector reduces to half-cell occupancy; integer forcing controls refute a covariant supplier while isolating ordinary unit sum closure.

[[research/g0_cycles/coupled_height_excursions/height_strip/_index|height_strip/]]: Full-height target transport and ordinary boundary pairs, with exact order and sign-twin obstructions.

[[research/g0_cycles/coupled_height_excursions/joint_word_kernel/_index|joint_word_kernel/]]: Joint conductor congruences give a legal-word kernel, but the proposed positive-semidefinite supplier remains unproved and its relaxed versions fail.

[[research/g0_cycles/coupled_height_excursions/letter_moves|letter_moves]]: Exact half-window offsets and positive letter transfers expose why their additive residue subgroup supplies no target word.

[[research/g0_cycles/coupled_height_excursions/macro_transport|macro_transport]]: Whole-block transport repairs a local zero-sum barrier, while global forcing controls and conditional unit rigidity isolate the distributed literal-source gap.

[[research/g0_cycles/coupled_height_excursions/minimum_arithmetic|minimum_arithmetic]]: An ordinary minimum gives a large A-count lower bound for arbitrary macro order; rational controls and a variable ternary quotient locate the unbounded-count gap.

[[research/g0_cycles/coupled_height_excursions/recursive_pairs|recursive_pairs]]: A uniform cross-difference invariant closes recursive pair exclusions; an exact rational source separates that arithmetic from source coverage.

[[research/g0_cycles/coupled_height_excursions/seed_returns|seed_returns]]: Canonical small-difference seeds, ordinary descent before a first height reversal, and the exact failure of unrestricted seed-return descent.

[[research/g0_cycles/coupled_height_excursions/two_run_macros|two_run_macros]]: Full-conductor exclusion for two grouped return families and an every-cut size obstruction motivate the uniform recursive-pair invariant.

[[research/g0_cycles/coupled_height_excursions/unit_laboratories/_index|unit_laboratories/]]: Exact finite comparison-map searches find no primitive even-even unit source in their stated domains, without a general exclusion inference.

***

## Target and standing

Start with one nontrivial positive integer cycle of primitive period $K=2t$
in the odd-only map, exponent total $2a$, and nonconstant absolute
half-discrepancy $H_i$.
The restricted target is a changed-value, positive integer literal $+1$ cycle
with a positive exponent word of length $t$ and total $a$, selected from the
full ordinary-integer sum and difference coordinates and their inverse lifts.
Its primitive period must be smaller than the original $2t$, and it must not
contain 1.

[[theory/g0_cycles/L2111_half_cell_target_equivalence/_index|L2111 reduces the target to occupancy of the half cell]]:
any positive integer word of length t and total a automatically has the
required primitive period, disjoint values and exclusion of 1. The
[half-cell analysis](half_cell_occupancy.md) keeps this unknown implication
separate from the proposed affine selection method.

**Standing: open.** This is an inherited restricted selector problem, not an
established keystone. Whole positive-cycle exclusion implies this selector;
the selector implies existence of an occupied shorter integral same-slope
cell. The converses and strict weakness are unproved. No argument here reduces
the other cells to the half cell or covers the other selector obligations.
No whole-cycle exclusion or Collatz proof is claimed.

The [half-coordinate source partition](../uniform_gcd_cycle_exclusion/changing_height/_index.md)
has two profiles: constant and nonconstant absolute half height. Large
half discrepancy is not a third profile. A selector here, together with
exclusion of the residual constant-height class and the held scoped
consumers, would exclude an even-even countercycle of globally least
primitive odd period. It would not show that such a least countercycle
must exist: odd-gcd and coprime primitive totals have no proved reduction
into the half-coordinate domain. Nor would it exclude every nonminimal
even-even cycle, since a shorter target might lie in an omitted class.
Nonhalf target levels for an even-even source are alternative operations,
not additional primitive source cases. Every proposed enlargement must
decrease below the original primitive period, rather than returning the
old cycle as the enlarged source's half target.

For the guarded residual constant-height family, let E_form exclude
D-divisibility of its genuine primitive rational words already satisfying
M-divisibility, E_all exclude ordinary cycles in that family, and E_min
exclude globally least countercycles in that family. Coprimality of D and
M gives E_form equivalent to E_all; the established directions are
L526 implies E_form equivalent to E_all implies E_min. The converses to
L526 and E_min implies E_all remain open. Genuine normalized return rings
reconstruct the same restricted source and do not enlarge its domain.
This elementary coverage distinction uses no L328 premise and grants no
keystone classification or verification tier.

## The coupled coordinates

For $h_i=\sum_{j<t}e_{i+j}-a$, put $H_i=|h_i|$, $m_i=\min(h_i,0)$,
$D=2^a-3^t>0$ and $M=2^a+3^t$. Define

$$
S_i=2^{-m_i}(x_i+2^{h_i}x_{i+t}),\qquad
U_i=2^{-m_i}(x_i-2^{h_i}x_{i+t}),
$$

$$\alpha_i=e_i+m_{i+1}-m_i,\qquad
\beta_i=\alpha_i+H_{i+1}-H_i.$$

Both words are positive, $t$-periodic, and have total $a$. The equations are

$$
2^{\alpha_i}S_{i+1}=3S_i+1+2^{H_i},\qquad
2^{\alpha_i}U_{i+1}=3U_i-\operatorname{sign}(h_i)(2^{H_i}-1),
$$

with $S_{i+t}=S_i$, $U_{i+t}=-U_i$.
[[theory/g0_cycles/L2100_coupled_height_decomposition/_index|L2100]] supplies these identities and the two-word decomposition; this is its
substantive use here. In particular
$B_S=DS_0=\rho(\alpha)+2^{H_0}\rho(\beta)$.
The ordinary integrality of both coordinates concerns this same source word.
It is not a pair of independently chosen rational loops.

## Full-height strip route

The [height-strip construction](height_strip/_index.md) represents
every actual source directly and avoids assuming A/B grammar coverage.
[[theory/g0_cycles/L2123_dyadic_strip_target_consumer/_index|L2123]]
proves the exact numerator test, ordinary target propagation and strict
positive strip bound. The source supplies a two-cycle of a finite
partial graph; a fixed point would supply its half-period target.
Existence of that fixed point at unit forcing remains open.
This supplier is sufficient for the selector; the converse would
require an unproved target-to-source-strip completeness theorem.

The forcing-47 control admits an explicit integral strip target even
though its zero-cut sign-twin halves fail. The full successful L1077
padded family is also inside this construction. These tests broaden
the operation without proving a universal supplier.

[[theory/g0_cycles/L2124_ordinary_sum_return_order/_index|L2124]]
refutes ordering the whole return using ordinary S alone, a reset cut,
or initial complementarity. The repair retains complementarity and
ordinary boundary valuations at every phase.
[[theory/g0_cycles/L2126_ordinary_boundary_pair_orientation/_index|L2126]]
states the resulting orientation inequality as open. A proof would
exclude the restricted nonconstant even-even source directly; its
strength is not classified as a keystone.

[[theory/g0_cycles/L2127_boundary_residue_window/_index|L2127]]
parametrizes the ordinary boundary pairs by a residue window and
isolates the actual source at zero closing defect, where its finite
continuation rank does not apply.
[[theory/g0_cycles/L2128_maximum_selector_forcing_error/_index|L2128]]
constructs a positive maximum-choice half word but leaves an exact
forcing-error divisibility obligation. The
[tested repairs](height_strip/maximum_selector.md) reach interior
strip heights: L2129 refutes boundary-only sufficiency at forcing 47,
while the full strip has an ordinary target for that source.

The [sign-twin formulas](height_strip/sign_twins.md) retain the exact
joint-conductor reconstruction. Proper flips can be rotations, and
[[theory/g0_cycles/L2125_proper_sign_twin_minimum_descent/_index|L2125]]
refutes forcing-covariant minimum descent. No failure of these
operations is an all-method obstruction to the selector.

## Affine and return arguments with open links

1. **Proved local interface.** Carry both words and both coordinates over the
   source's actual height changes using [[theory/g0_cycles/L2100_coupled_height_decomposition/_index|L2100]]. No unit-excursion reduction is
   assumed. The decomposition remains valid for arbitrary height jumps.
2. **Proved complete-block identity.** [[theory/g0_cycles/L2101_excursion_affine_boundary_equation/_index|L2101]] supplies the exact literal
   defect and the correction transport for $Z_i=(2^{d_i}S_i-c_i)/N$.
   A block of source total $A$ and target total $B$ must obey
   $d'=d+A-B$ and $2^Bc'=3^nc+2^dF-N\rho(v)$.
3. **[GAP 1: global selection.]** Use the full ordinary integer $U$ and inverse
   lifts to choose positive target letters, dyadic offsets, and a common
   positive odd denominator, compatible at every boundary and around the
   complete half return. The surviving equation is

   $$2^{d_0}B_S=N\rho(v)+Dc_0.$$

   A local changed-value correction exists, but its unchanged-letter complement
   does not close. Selecting this closed correction remains unknown.
4. **[GAP 2: common conductor, for this affine route.]** If $\gcd(N,D)>1$, supply the missing prime
   valuations of $\rho(v)$ or choose a different correction. Full source
   closure gives only $D\mid N\rho(v)$ after clearing powers of two.
   Unlicensed division by the common factor is not a repair. This is not
   an additional obligation of every target: another proof of half-cell
   occupancy would bypass this particular affine representation.
5. **Proved conditional target consumer.** If step 3 closes and
   $\gcd(N,D)=1$, [[theory/g0_cycles/L2101_excursion_affine_boundary_equation/_index|L2101]] proves ordinary target integrality, positivity,
   exact valuations, primitive period at most $t<2t$, and exclusion of target
   1. The period comparison uses the original primitive source, never an
   artificially repeated presentation.
6. **Proved conditional return estimates.** A second route carries the
   ordinary source potential through reversals. [[theory/g0_cycles/L2102_changing_height_floor_return/_index|L2102]] proves strict
   decrease of $P=(S-\operatorname{sign}(h)U)/2$ when the positive difference
   outputs $r,s$ satisfy $r+2s<\min_{i<n}(2^{H_i}-1)$.
   Separately, [[theory/g0_cycles/L2103_positive_height_small_endpoint_return/_index|L2103]] proves decrease of the ordinary light value
   $Y=P/2^H$ through arbitrary positive-height dips when
   $3r<2^{H_0}-1$ and $3s<2^{H_n}-1$. Its proof uses an invariant cone
   and exhausts both exceptional entry states.
7. **Proved ordinary zero-passage repair.** With zero heights allowed, the estimate at
   reference $Y=1$ is the refuted assertion [[theory/g0_cycles/L2104_zero_height_reference_bound/_index|L2104]], whose retained counterexample
   contradicts that bound. The stronger bound $3\nu+\eta<3$ remains
   unproved as a uniform real-reference assertion. The ordinary-lift
   conclusion is proved by
   [[theory/g0_cycles/L2106_integer_zero_height_return/_index|L2106]]:
   integer rounding gives $X_n\le3Ys$, hence physical endpoint $x_n<Y$.
   [[theory/g0_cycles/L2105_local_integer_return_residue/_index|L2105 supplies the complete local lift class]],
   so this also proves $\nu<1$ and $b>\eta/(1-\nu)$ for every path
   with the stated small endpoints. The stronger real-reference claim is
   unnecessary for this consumer.
8. **[GAP 4: coverage and global compatibility.]** The zero return
   estimate does not make every interval between consecutive seeds admissible.
   The [seed decomposition](seed_returns.md) proves that every hypothetical
   primitive even-even integer cycle must have an earlier non-seed height
   reversal inside some seed interval. Ordinary light descent on arbitrary
   seed intervals is false: the retained integer interval sends 639 to 911.
   No passage from the admissible local returns to a global shorter target
   is supplied.
9. **Proved on a global test family, with a source qualification.**
   [[theory/g0_cycles/L2107_two_run_seed_macro_nonintegrality/_index|L2107 excludes every grouped A/B macro fixed point from ordinary integrality]],
   using L328's published-source-qualified irrationality bound. Its
   [two-run conductor argument](two_run_macros.md) uses the full closure
   equation that local inverse lifts omit. A complete-block regrouping also
   closes the family generated by $AB^{13}$ and $AB^{14}$ in two grouped
   runs. [[theory/g0_cycles/L2109_recursive_pair_nonintegrality/_index|L2109 supplies a uniform invariant for all recursively concatenated block pairs]]:
   two centered divisibility conditions eliminate every power pair, with no
   finite exception left. [[theory/g0_cycles/L2110_recursive_pair_coverage/_index|Rational source coverage is refuted]],
   even after allowing block powers. Ordinary-source coverage, arbitrary
   source seed intervals and the global selector remain open.
10. **Proved for arbitrary macro order below an explicit count.**
    [[theory/g0_cycles/L2112_seed_macro_minimum_count/_index|L2112 forces at least 52993280844451350647418443999010 A occurrences in every ordinary mixed A/B closure]],
    with arbitrary B-run lengths. Its [integer minimum argument](minimum_arithmetic.md)
    uses exact boundary valuations and a finite Farey certificate, with no
    external convergence floor or logarithm measure. Unbounded A count
    remains open, and arbitrary source intervals still need not use A or B.
11. **Refuted forcing-covariant supplier.**
    [[theory/g0_cycles/L2113_forcing_covariant_half_cell_descent/_index|L2113 gives primitive ordinary 3x+125 and 3x+251 sources with empty half cells]],
    despite ordinary unit-normalized U and source values above 5d.
    Small seeds and prime forcing do not repair this model. Unit S has
    denominator d; the original ordinary literal +1 source is absent.
    This refutes the covariant attempt and preserves the full source
    integrality requirement in the remaining selector gap.
12. **Proved conditional spread restriction at unbounded count.**
    [[theory/g0_cycles/L2114_seed_macro_spread/_index|L2114 forces relative spread greater than 1+N^9 in every primitive ordinary A/B or Q expansion]],
    with qualified L328 and the actual least macro period N. This excludes
    polynomially bounded spread, not the large-excursion remainder.
    [[theory/g0_cycles/L2115_literal_cut_core_obstruction/_index|L2115 shows that literal cuts and reverse concatenation preserve the full conductor in the cross-difference core]].
    The [replacement input](context_spacing.md) is a controlled change of
    that core or an exclusion of the large ordinary excursion. Neither is
    supplied for every source.
13. **Proved conditional exclusion from separated contexts.**
    [[theory/g0_cycles/L2116_macro_context_rigidity/_index|L2116 excludes every primitive ordinary macro word with a repeated block of physical weight at least v/50]],
    at the counts allowed by the minimum bound. It compares two actual
    rotated closures, and applies even when the block is not a consecutive
    power. [[theory/g0_cycles/L2117_high_excursion_power_supplier/_index|L2117 refutes a rational long-power supplier despite a large minimum and large excursion]].
    That control has a separated context meeting L2116. The
    [remaining excursion input](excursion_reductions.md) concerns ordinary
    words without such long contexts; coordinated swaps give an exact
    zero-sum condition but no proper subset supplier.
14. **Proved minimum decrease conditional on a proper subset.**
    [[theory/g0_cycles/L2118_proper_run_swap_minimum_descent/_index|L2118 turns any proper integral subset of complete-run swaps into a cycle with smaller minimum]].
    It uses the subset or its complement to preserve the B step into
    the original minimum, and permits arbitrary A-run lengths. This
    supplies the decreasing effect inside a fixed-count macro cell.
    Excluding the minimal zero-sum alternative at unit forcing remains
    open. No original primitive-period decrease is inferred from this
    different internal rank.

The positive implications use the author-recorded statements L2100, L2101,
L2102, L2103, L2105 and L2106. The refutation of L2104 identifies the failed
real estimate. These local calculations use no external theorem.
The separate L2107 and L2109 global tests use the qualified published input in L328;
its qualification is retained, and no independent tier is asserted here.

## Literal transport and algebraic controls

The [whole-block transport](macro_transport.md) supplies an exact
ordinary minimum-descent consumer, a repaired local first test and the
bounded discrepancy between the W and Y congruences. Its global
permutation control has a primitive one-orbit realization at changed
forcing and blocks the proposed one-run/two-run endpoint. The full
ordinary unit supplier remains open and, conditionally on L328, must
use a distributed edit.

The [half-cell source tests](half_cell_occupancy.md) also retain separate
split-prime and ordered number-field countermodels to enlarged selector
premises. Neither has the ordinary integer source package. The
[joint legal-word kernel](joint_word_kernel/_index.md) is tested at its
exact failure point; its full unit-source positivity is unproved.

## Failure analysis and the next mathematical test

The unchanged-average numerator equation omits the offset $c$ and therefore
does not characterize general changed-value corrections. A nonzero correction
repairs one complete excursion but fails to glue to an unchanged complement.
The next affine attempt must change the complementary letters or its scale,
or select another correction globally. The denominator criterion
[[theory/g0_cycles/L1080_affine_reconstruction_denominator_criterion/_index|L1080]]
explains a reconstruction boundary after a target is supplied; it is a scope
comparison, not an impossibility theorem for selecting the target using $U$.

The real return route discards the lattice at $H=0$. Carrying the actual
integer coordinate repairs that loss, because an integer residual at most
$2^{-\alpha}<1$ is nonpositive. The [diagnostics](diagnostics.md) distinguish
that theorem from the stronger real-reference tests. The next global input
must handle the interior negative intervals exposed by the seed decomposition.

A proposed arithmetic repair based on [letter moves](letter_moves.md)
fails at a different link: their additive residue subgroup is always full,
even in cells with no integral target. Legal word paths retain a positivity
and compatibility condition that free linear combinations lose. The
[two-run macro test](two_run_macros.md) supplies a successful full-conductor
comparison on two restricted grouped families. Uniform size dominance at
any cyclic cut, after only the terminal B-run cancellation, is
[[theory/g0_cycles/L2108_uniform_macro_cut_size_dominance/_index|refuted by a primitive rational source with integer U]].
Regrouping complete returns repairs that counterfamily. The
[recursive-pair argument](recursive_pairs.md) provides a uniform saving
invariant and treats the smallest power case through a second centered
closure. Its coverage does not follow from rational source closure and
integer U: the primitive word with B runs $(12,14,16)$ lies outside even
the grammar enlarged by power operations. A full ordinary-source coverage
argument, or a controlled cross-difference beyond this grammar, is the
remaining input. Neither is asserted here.

The [minimum arithmetic](minimum_arithmetic.md) distinguishes that raw
comparison from full cancellation of powers of two and three. Ordinary
integrality supplies a large minimum and closes arbitrary macro order
below the count in L2112. A larger compressed rational control defeats
the fully cancelled comparison at every cut while exceeding the minimum.
A variable ternary quotient preserves ordinary integrality but changes
the return equation; its local arithmetic admits a small quotient on an
ordinary finite path and supplies no cyclic literal selector.

The [excursion reductions](excursion_reductions.md) separate a failed
long-power supplier from a successful consumer using separated equal
contexts. The latter excludes another unbounded-count class. Literal
unit closure in the large-spread, short-context remainder still needs a
global arithmetic supplier. The full-set swap relation only rotates the
cycle. A proper integral subset supplies minimum descent by L2118, but
its existence remains unknown at unit forcing; the tested different-forcing
control admits no such subset. A minimum-minimizing ordinary word in a
fixed-count cell must have a minimal zero-sum defect sequence.

The [half-cell analysis](half_cell_occupancy.md) tests a separate global
repair: transporting full source closure across a change in forcing.
Its exact counterexamples have integral unit U and no fair target.
Requiring ordinary unit S repairs the source premise, but its implication
to an occupied half cell is precisely the still-open target supplier.

The [controls](diagnostics.md) retain the rational $(t,a)=(10,16)$ and
$(23,37)$ models, the integer-sum counterfeit, the successful padded family,
the local $(329,41)$ pair, the sign and multiplier controls, and forcing 59.
They distinguish failures of a local rule from failures of the restricted
full-integer selector.

[[research/g0_cycles/integral_conductor_systems/surgery_and_folds|The
full-conductor transfer comparison]] gives an exact further limit: an
adjacent unit exponent transfer from an integral unit-forcing source has
reduced denominator equal to its absolute conductor. This rules out that
move when the conductor exceeds one, while nonadjacent and coupled
changed-letter selection remains open.
