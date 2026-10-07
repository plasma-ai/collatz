---
name: research/g0_cycles/corner_slice_2e58_l369/doors/rung_2e60/leads/scalability_selection
desc: |
  A finite route choice for corner certificates: necessary word and tail
  resolution, exact singleton pressure, endpoint counterexamples, and a
  152-object finite discriminator with a dominant-band transfer obstruction.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-09-13T04:54:26Z
updated: 2026-10-07T20:55:07Z
---

# research/g0_cycles/corner_slice_2e58_l369/doors/rung_2e60/leads/scalability_selection

[[research/g0_cycles/corner_slice_2e58_l369/doors/rung_2e60/leads/_index|..]]

[[research/g0_cycles/corner_slice_2e58_l369/doors/rung_2e60/leads/scalability_selection/evidence/_index|evidence/]]: Deterministic bounded checks for the word and tail resolution bounds,
retained-manifest endpoint diagnostics, and finite continuation and
Haar counterexamples; no new symbolic partition.

[[research/g0_cycles/corner_slice_2e58_l369/doors/rung_2e60/leads/scalability_selection/resolution_bounds|resolution_bounds]]: Author-recorded derivation of necessary congruence resolution for two
finite certificate grammars, a sharp compatibility relaxation, and
exact endpoint, continuation and Haar counterexamples.

***

Investigate **endpoint-clipped terminal-tail certificates on the existing
332-candidate slice** before using another exact-word rung as evidence for
scale. A checked congruence obstruction requires at least **153 fixed-word
objects**, compared with the delivered 161. The corresponding necessary
bound for terminal tails is **96**, leaving a concrete representational
question. These are bounds for two specified certificate grammars, not
limits on every congruence argument or algorithm. Both are attained at
h = 50: the symbolic-prefix lead's clipped fixed-word optimum has 153
objects, and L722's terminal-tail family has 96 (see the last section).

The baseline discriminator is precise: **can the same 332 candidates be
partitioned into at most 152 nonempty terminal-tail DIP/BUDGET objects, with exact
finite coverage?** Such a partition would beat the lower bound for every
fixed-word partition on this domain. This is a criterion for assessing a
separately checked construction, not a claim that the comparison remains
unsolved. This baseline assessment retains the necessary bounds and
counterexamples; it does not contain an attained tail partition.

The [derivation and counterexamples](resolution_bounds.md) specify both
grammars and prove the necessary bounds. The
[[research/g0_cycles/corner_slice_2e58_l369/doors/rung_2e60/leads/scalability_selection/evidence/_index|bounded evidence rebuilds the inputs and checks the finite comparisons]].
The new model arguments and diagnostics are author-recorded; they have no
independent verification tier.

## What the retained evidence permits

The baseline
[[research/g0_cycles/corner_slice_2e58_l369/doors/rung_2e60/leads/symbolic_prefix_certificates/_index|symbolic-prefix lead retains complete fixed-word partitions at h = 50, 54 and 55]].
Their object counts are useful calibration. The h = 50 obstruction shows
that improving the producer inside the fixed-word grammar can save at
most eight of its 161 objects on that slice; the lead's clipped
fixed-word optimum attains 153. A larger fixed-word rung
can still answer a separately specified construction or checking question;
its priority as a test of a better representation is weaker.

| h = 50 diagnostic | Exact terminal word | Terminal valuation tail |
| --- | ---: | ---: |
| Necessary object count, by incompatible starts | 153 | 96 |
| Starts that must be singleton objects | 107 | 59 |
| Of these, forced singleton by slice width alone | 79 | 46 |
| Compatibility graph components, a weaker bound | 148 | 78 |

The tail column concerns a restricted grammar: a common exact prefix,
one lower bound on its next valuation, and a uniform certificate at that
depth. It permits residue refinements and interval clipping. It does not
allow later bounds obtained by separately examining different continuations.
The count 96 is the optimum of a necessary-compatibility relaxation,
**not an attained tail partition count**. In particular 84 prefix groups
cannot constitute such a partition of all 332 starts.

Grouping the delivered objects by their earlier word does not solve the
endpoint problem:

| Retained slice | Objects | Singleton objects | Earlier-word groups | Groups failing one common minimum-letter tail test |
| --- | ---: | ---: | ---: | ---: |
| h = 50 | 161 | 117 | 84 | 16 |
| h = 54 | 37027 | 28817 | 18802 | 3266 |

The last column tests DIP at the smallest group member and BUDGET at the
largest, using the group's least terminal letter. Failure obstructs that
specific single tail even on the known members. Success alone does not
check omitted members, disjointness, or optimality. The h = 54 row is static
arithmetic on its retained manifest; no h = 54 start is walked here.
Neither row establishes an object-growth or runtime theorem.

The slice comparison also changes which bands are populated. Let
`b_r=floor(T'(1+(2/3)^r))` in the notation of the derivation. Exact counts
of `x=-1 mod 2^(r+1)` in the clipped bands give:

| Slice | Populated bands | Lowest band's count | Next band's count |
| --- | --- | ---: | ---: |
| h = 50 | 39 through 46 | r = 39: 100 | r = 40: 154 |
| h = 54 | 32 through 46 | r = 32: 76127 | r = 33: 336837 |
| h = 58 | 26 through 46 | r = 26: 674156252 | r = 27: 245554566 |
| h = 60 | 22 through 46 | r = 22: 18099434336 | r = 23: 19889919856 |

These are floor-formula evaluations using the retained certified edges,
with no orbit traversal of the larger slices. At height 2^60, bands 22
and 23 contain 37989354192 of the 47934314122 candidates. The largest
h = 50 band has only 154. In phase coordinates a refinement by eight
additional bits already forces singleton occupancy in that small band;
the analogous sufficient threshold in band 23 is 35 bits. These occupancy
thresholds do not predict the resolution a certificate needs. Singleton
fractions from h = 50 or 54 therefore provide no quantitative transfer to
the dominant 2^60 bands in either direction.

## Hypotheses and the finite boundary

The unconditional target uses
[[theory/g0_cycles/L369_corner_slice_2e58/_proof|L369 sections 3--5 for the safe PINCH candidate set and proper-depth DIP/BUDGET soundness]],
with the shared certified-constant construction in section 7. The odd map
and integer floor are stated in the derivation. Its 332 starts lie inside
the already-held
[[theory/g0_cycles/L369_corner_slice_2e58/_index|tier-0 L369 exclusion at exactly height 2^58]].
The local checks do not replay that billion-candidate record.

The finite-band alternative provides a useful model comparison:
[[theory/g0_cycles/L718_finite_depth_two_corner_band/_index|L718 uses terminal crossing tails and exact occupied phase counts at band 20]].
Its tier-0 statement counts 452598119648 depth-two firings among
537027836109 phases, leaving 84429716461 outside that firing event. Its
3685 firing tails include 1594 occupied tails and 260 singletons, with
phase modulus as large as 2^72. These figures are inspected baseline
evidence, not a new band replay or a closed residual.

That band result provisionally consumes
[[theory/g0_cycles/L620_corner_crossing_survival_density/_index|L620(B), which needs both alpha greater than one and its H condition]].
The repaired L620 statement remains tier 0. Its Haar survival and firing
probabilities concern different events; neither alone counts a bounded
integer residual.
[[theory/g0_cycles/L719_bounded_start_position_threshold/_index|L719 bounds crossing positions and supplies H on its stated bounded domain]],
also at tier 0. Its uniform implication through 85 crossings below 2^75,
with initial position parameter `1<=r<=200`, does not supply a firing
inequality or finite coverage. Its full-profile
cylinder bound cannot be assigned to a class that fixes only a terminal
tail. The proposed DIP/BUDGET comparison consumes none of these tier-0
implications.

## What would change the choice

Meeting the finite discriminator needs a disjoint family in the stated
tail grammar, the exact support occupancy and extremal certificate for every member,
and total occupancy 332. No unexplained residual, conditional ALPHA
credit, or estimated occupancy can substitute for that equality. A family
of at most 152 objects would establish a strict finite separation from
fixed words. Attainment belongs with that family's evidence; it does not
turn the two small slices into a scale estimate.

For scale, the missing link is **finite cost transfer in the dominant
bands**, with exact endpoint occupancy. Restricting phase v to one of the
residues modulo `2^s` measures that imposed subproblem. Summing all roots
would measure a partition constrained to those roots, which can cost more
than a partition that stops above them. The derivation gives an exact
refinement-cost formula and a retained nine-member support for which one
certificate becomes eight under three extra forced bits. Thus a selected
subtree neither supplies the missing sibling costs nor proves an estimate
for an unrestricted band partition.

The next scale-relevant question is a bound on this refinement cost and
the occupied unresolved supports across bands 22 and 23. A uniform bound,
or complete exact accounting for a specified finite family, would justify
reconsidering scale. A few selected subtree counts without such a bridge
would not. That bound is an open mathematical obligation; no subtree
production is retained here. The retained two-start example already
prevents one tempting merge. The seven-start example shows that the formal
all-ones continuation need not be realized in a clipped interval, so a
claim of canonical optimality needs an extra argument. A small Haar mass
can coexist with every member of a finite interval; a scale claim therefore
needs exact occupancy or a uniform discrepancy bound strong enough for
emptiness, alongside a bound on certificate-description costs.

There is **no full 2^60 closure, no complexity theorem from observed sizes,
and no tier promotion**. The
[[research/g0_cycles/corner_slice_2e58_l369/doors/rung_2e60/_index|2^60 roadmap still needs exact gap endpoints and checked remainder coverage]].
This assessment uses retained baseline sources and the bounded checks
described here. A separately supplied attainment result must be assessed
with its own exact inputs, coverage checks and standing.


## Realization of the retained h50 tail discriminator

The separate [[theory/g0_cycles/L722_clipped_terminal_tail_partitions/_index|L722 h50 product realizes the 96-object terminal-tail lower bound]]
with a complete 332-member partition and a matching incompatible basis. Its
4516 valuation parameters include 4420 exact-prefix letters and 96 terminal
thresholds. This settles the 152-object comparison in that grammar using
that product's own retained evidence. The 19-check, 341-start evidence
here remains an assessment of necessary graph bounds and endpoint limitations.
Only this lead's derivation and evidence and the separately checked retained
h50 tail family support this comparison. No other construction is used
or validated by it.
