---
name: research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return
desc: "The full-return sum-integrality gap after strengthening the ordinary grid, testing graph ceilings, and locating the first large reversal."
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-28T05:35:05Z
---

# research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return

[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/_index|..]]

[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/evidence/_index|evidence/]]: Exact checks of residual-height local lifts, finite graph controls, ratio identities, and complete bounded-denominator magnitude orbits.

[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/graph_controls|graph_controls]]: Exact finite difference graphs with arbitrary normal delays and mixed-gain closed walks whose positive rational sums are unbounded.

[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/identities|identities]]: Exact phase-ratio identities, the necessary entrance condition for a mass bound, and qualified size bounds for paired exchanges.

[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/joint_particles/_index|joint_particles/]]: Integral joint particles, exact complete flag minima and full-conductor word operations, with the actual-source supplier still open.

[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/ordinary_phase_charge/_index|ordinary_phase_charge/]]: Ordinary phase descent, pair maxima and the complete-source compensating-gain gap at actual height.

[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/_index|valuation_order/]]: Eligible valuations, fixed-core clocks, and the full reversal-unit conductor condition for the constant-height ordinary-source residual.

[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/word_event_constraints/_index|word_event_constraints/]]: Full-source obligations left by finite high-event controls and exact complete-word residue paths.

***

The constant-height residual target remains open. The
[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/_index|sum-fold sketch]]
concerns a globally least nontrivial-period positive integer $3x+1$ cycle
with $K=2t$, $A=2a$, $D=2^a-3^t>0$, $M=2^a+3^t$, constant nonzero
absolute half-height $H\ge21$, and

$$\gcd(2^H+1,D)>1,\qquad \gcd(2^H-1,M)>3.$$

The held height and reversal-count reductions leave $H\ge37$,
$H\notin\{39,43\}$, and $r\ge19$, retaining the qualification of
L328 wherever used. A minimum-maximum representative within the globally
least-period class has full joint height order $2H$. None of these
reductions is a solution to the remaining class, and no strict weakness
relative to whole cycle exclusion has been established by a referee.

## Encoding and the missing input

Put $B=2^H$, $C=B+1$, $c=B-1$. In the oriented pair $(l,\sigma)$,

$$
z=\frac{l+B\sigma}{C},\quad W=l-B\sigma,\quad w=W/c,
\qquad
l=\frac{Cz+W}{2},\quad \sigma=\frac{Cz-W}{2B}.
$$

The sum and difference must come from the same full word and reversal
pattern. If their respective affine numerators are $\rho,\rho_s$, then
the complete forcing-one tests are

$$D\mid C\rho,\qquad M\mid c\rho_s.$$

This is the
[[theory/g0_cycles/L2012_closed_twisted_loop_surgery/_index|full conductor criterion]],
not separate tests at selected primes. The actual denominators
$\delta=\operatorname{den}(z)$ and $d=\operatorname{den}(w)$ satisfy
$\delta\mid C$ and $d\mid c$. A finite local trajectory can satisfy
both denominator conditions without defining any closed return.

The complete route now has the following precise interface.

1. The common-source encoding, the held coprime fold and height/order
   reductions retain their stated scope. The coprime fold needs global
   minimality, not merely a word's least period.
2. [[theory/g0_cycles/L2008_constant_height_normal_one_exclusion/_index|All-normal-one descent]]
   excludes that entire word family. The
   [[theory/g0_cycles/L2011_sum_grid_block_obstruction/_index|fixed H37 profile exclusions]]
   also remain available. Nonunit normal letters and unbounded profile remain.
3. [[theory/g0_cycles/L2014_two_sided_ordinary_sum_grid/_index|The two-sided ordinary grid]]
   gives, at two equal difference states with the same tagged incoming and
   outgoing words, the spacing
   $k2^{A_++1}3^{q_-}\mid\Delta\sigma$, where $k=C/\delta$.
   A strict upper bound by this modulus would prevent a repeated tag.
4. **[GAP 1]** Prove such a global size bound or another exclusion of its
   unbounded quotient. The
   [[theory/g0_cycles/L2015_residual_height_unbounded_local_lifts/_index|H37 local family]]
   disproves a bound using only finite ordinary inverse phases, both actual
   denominators, full height order and a large output. Global closure is
   absent from that family and is the missing premise.
5. [[theory/g0_cycles/L2016_finite_graph_affine_ceiling/_index|A graphwise sum ceiling]]
   is an alternative conditional consumer: a finite graph admits one exactly
   when all its cycle gains are below one. **[GAP 2]** Neither graph
   finiteness nor this contraction property is proved for the residual.
   The
   [[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/graph_controls|finite mixed-gain control]]
   shows that finiteness alone gives no ceiling.
6. [[theory/g0_cycles/L2017_first_large_event_valuation/_index|The first-large-event theorem]]
   gives $H<\Lambda(d)$ without assuming that its seed orbits are finite.
   Its exact finite denominator application excludes $d\le100000$ in
   the residual. **[GAP 3]** A uniform bound as $d$ grows is unknown.
7. **[GAP 4]** A source-specific surgery could replace a ceiling: supply a
   proper return satisfying the complete cut divisibility or a paired
   exchange preserving both conductors and decreasing the original rank.
   The identities and bounded-operation obstructions do not supply it and
   do not disprove its existence.

All completed statements here are author-recorded. Conditional assembly
requires a supplier for the open links; no theorem identifies this corrected
full-return problem with a finite-block problem or proves its strict weakness.

## Exact failures and scope

| Attempted implication | Standing | Required repair |
| --- | --- | --- |
| Adjacent integer phases give a bounded sum quotient | False locally, even at H37 with both actual denominators | Use the entire ordinary closed return |
| A finite difference graph has finitely many run words | False: the two-vertex control permits arbitrary normal delays | Prove absence of these delays or retain their unbounded parameters |
| A finite difference graph bounds its positive periodic sums | False without contraction: mixed-gain loops have unbounded sums | A residual-specific contraction theorem or another arithmetic bound |
| A large output gives a large harmonic mass within its current run | False without an entrance condition | Retain the initial ratio and all intervening reversals |
| Paired exchanges must always use a fixed fraction of the word | Not justified without controlling subloop gains | Use the qualified or coarser bound in the supporting identities |
| A bounded reversal count automatically invokes a general Baker/LLL exclusion | Unproved | Supply the precise parametrization and an actual exclusion theorem |
| No forcing-one full-conductor operation exists | Unknown, not asserted | A global structural supplier remains possible |

The
[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/identities|ratio and exchange identities]]
preserve the exact usable statements and their failed extensions. A normal
path can revisit an eligible vertex arbitrarily often; a finite edge
automaton may therefore require infinitely many compressed runs. An actual
periodic source visits finitely many states, but that tautology provides no
uniform finite graph.

For comparison only, the ordinary block counts discussed in
[[../library/simons_2005_no_two_cycles/_index|Simons's two-cycle analysis]]
are not these reversal counts. The rational-cycle parametrization in
[[../library/lagarias_1990_rational_cycles/_index|Lagarias's rational-cycle source]]
does not turn the rational controls here into ordinary integer cycles.
Neither source is used as a new exclusion premise.

## Controls and ordinary integrality

The literal cycles used as controls have the following words.

| Map and starting value | Odd period | Total exponent | Word |
| --- | ---: | ---: | --- |
| $3x-1$, 5 | 2 | 3 | $(1,2)$ |
| $3x-1$, 17 | 7 | 11 | $(1,1,1,2,1,1,4)$ |
| $3x+1$, $-1$ | 1 | 1 | $(1)$ |
| $3x+1$, $-5$ | 2 | 3 | $(1,2)$ |
| $3x+1$, $-17$ | 7 | 11 | $(1,1,1,2,1,1,4)$ |
| $5x+1$, 13 | 3 | 7 | $(1,1,5)$ |
| $5x+1$, 17 | 3 | 7 | $(1,3,3)$ |

Their total exponents are odd; their periods are not all odd. Repeating
them to obtain both even totals gives zero half-height. Negative sources
fail positivity. Negative forcing changes the positive affine constants
and the ratio inequality; multiplier five changes the seed map and the
gain estimate consumed from L1084. The generic grid and positive-affine
graph theorem alone would also hold in other settings and claim no exclusion.

The height-31 difference control has coprime sum guard and is outside this
residual. The local transition $(213,35)\to(5,53)$ has no full closure.
The H37 family strengthens this latter control by preserving the actual
sum and difference denominators at every displayed phase. Both remain
local controls, not cycle witnesses.

## Consequence for the sketch

The strongest local repair still leaves an arbitrary positive arithmetic
progression. Changing to a global affine ceiling locates a precise sufficient
condition, but finite graph structure does not imply it. The mixed-gain
control retains a fixed difference graph and full positive rational closure
while the sum grows without bound. Thus full ordinary sum integrality is a
substantive missing input, not a consequence of the phase inequalities.

The hardest open link is unbounded full-return sum integrality on the
admissible odd-reversal graph, including normal delays, or a global operation
that preserves both complete conductors and decreases the original rank.
The missing input is unknown. No construction retained here supplies it.

[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/joint_particles/_index|The joint-particle continuation]] keeps both conductors
in one integral representation and tests complete original-rank changes.
Its local vanishing-mass ray refutes only local substitutes; its global
fixed-word minima and repeated-block escape are changed-forcing controls.
The actual-source selector satisfying both full unit-forcing conductors
remains open.
