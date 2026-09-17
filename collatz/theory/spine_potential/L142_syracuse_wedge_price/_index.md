---
name: theory/spine_potential/L142_syracuse_wedge_price
desc: |
  L142 (Syracuse wedge price): on 3n+1, every off-base
  non-descending span of p odd steps has total halvings
  4e <= 7p - 1 (certificate 10^4 < 3^4 * 2^7) -- a quarter-bit
  deficit per odd step below the 2-bit line; at or above natural
  rate (e >= 2p) descent is forced. On 5n+1 the line flips
  (ceiling 2e <= 5p - 1): the deficit is 6-specific. Composed
  with the L112 episode budget it is the LP hook. Proved; map:
  Syr, 5n+1 mirror in-statement.
tags: []
sources: []
id: L142
statement: |
  Write Syr(x) = (a x + b)/2^{v(x)} on odd x, Collatz
  (a, b) = (3, 1). A span is a window of p >= 1 consecutive
  Syracuse blocks of a positive orbit, with values x_0, ..., x_p
  (relabeled inside the span) and total halvings
  e = v_0 + ... + v_{p-1}. A span is non-descending if
  x_p >= x_0, and off-base if x_j >= 3 for all j < p
  (equivalently: no block of the span starts at the base value 1;
  odd positive values are 1 or >= 3). Then: (i) CLEARED SPAN
  IDENTITY: over any span of any (a, b) block map, exactly and in
  integers, 2^e x_p prod_{j<p} x_j = x_0 prod_{j<p} (a x_j + b).
  (ii) QUARTER-BIT DEFICIT, (a, b) = (3, 1): every off-base
  non-descending span satisfies 4e <= 7p - 1, certified by the
  single integer comparison 10^4 = 10000 < 10368 = 3^4 * 2^7;
  hence the halving deficit below the natural 2-bits-per-step
  line is at least a quarter bit per odd step,
  2p - e >= (p + 1)/4. Contrapositive: an off-base span with
  e >= 2p descends strictly (x_p < x_0) -- natural-rate halving
  forces descent, and on off-base spans e >= 2p never coexists
  with x_p >= x_0. (iii) 5x+1 REVERSAL, (a, b) = (5, 1): the
  natural-rate line flips sides. Growth: every span with e <= 2p
  grows geometrically, 4^p x_p > 5^p x_0 (in particular
  x_p > x_0: descent on 5x+1 REQUIRES above-natural halving) --
  wedge sign 3 < 2^2 < 5. Ceiling: off-base non-descending spans
  admit halvings up to 2e <= 5p - 1, certified by
  16^2 = 256 < 288 = 3^2 * 2^5 -- 5/2 bits per step, strictly
  ABOVE the 2-bit line: no deficit is forced, and the
  believed-divergent 5x+1 orbit of 7 realizes above-natural
  non-descending spans with all values >= 3. The (ii) mechanism
  is therefore 6-specific: its conclusion FAILS on (5, 1).
  (iv) COMPOSITION WITH THE EPISODE BUDGET: on any off-base
  non-descending span containing block-disjoint completed
  episodes with entry depths d_i and exit residuals r_i in the
  sense of L112 (iv), sum_i (d_i - r_i) <= e <= (7p - 1)/4.
  Depth spending on non-descending spans runs strictly below 7/4
  bits per odd step while the unconditional prefix budget allows
  2 bits per step: the gap (>= 1/4 bit per odd step) is what a
  regime-II obligation family may charge against ascents. By
  (iii), an obligation family whose feasibility does not consume
  (ii) (or an equivalent 6-specific input) has its conclusion
  inhabited by 5x+1 data [map: Syr, 5n+1 mirror in-statement]
status: proved
tier: 0
lean: Collatz.L142.claim
depends_on: [L92, L112]
created: 2026-07-23T13:20:00Z
updated: 2026-09-05T00:54:50Z
---

# theory/spine_potential/L142_syracuse_wedge_price

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L142_syracuse_wedge_price/_proof|_proof]]: Proof of L142 (Syracuse wedge price): (i) by multiplying the
block relations and clearing denominators from the L92 identity,
(ii) and (iii) by one per-factor bound plus one strict integer
certificate each, (iv) by composing the L112 charge inequality
with the (ii) cap.

[[theory/spine_potential/L142_syracuse_wedge_price/evidence/_index|evidence/]]: Machine evidence for L142: the integer certificates, the span
identity on three maps, the deficit sweep, the zero-hit
natural-rate scan with its armed 5x+1 control and trivial-cycle
exhibit, the reversal data on the 5x+1 orbit of 7, the episode
composition ledger, and the per-floor rate certificates.

***

**Significance.** The price side of the family line: while
[[theory/spine_potential/L112_germ_channel_lockin/_index|L112]] converts germ
rides into an additive charge ledger, this page prices what
non-descending stretches of a positive orbit may spend. On the Collatz
map, halving at the natural rate of 2 bits per odd step is incompatible
with non-descent away from the base value: every off-base non-descending
span runs a strict quarter-bit-per-step halving deficit, certified by one
integer comparison. The contrapositive is the usable direction --
natural-rate halving forces strict descent -- and the composition (iv)
turns the deficit into the LP-consumable inequality
sum(d_i - r_i) <= e <= (7p - 1)/4 on episode-carrying spans. The 5x+1
reversal (iii) is the falsifier gate run at lemma level: the identical
derivation on (5, 1) lands ABOVE the natural line, and the orbit of 7
inhabits exactly the configuration the deficit forbids on (3, 1) -- any
obligation family satisfiable without a 6-specific input is dead on
arrival, and (iii) makes that auto-kill lemma-grade.

**Conventions.** Spans relabel a window of the orbit: x_0 is the window
head, not the orbit start. Off-base constrains only the p window-head
values x_j (j < p); x_p is unconstrained (non-descent supplies
x_p >= x_0 >= 3 when needed). The natural rate is e = 2p, the halving
budget of the prefix cap of
[[theory/spine_potential/L112_germ_channel_lockin/_index|L112]] (iv). Episode
entry depths and exit residuals are those of L112's ledger, booked for
episodes completed inside the span. The cleared span identity (i) is
[[theory/spine_potential/L92_renormalized_value_identity/_index|the
renormalized product identity (i') of L92]] with denominators
cleared, as the proof of (i) states.

**Scope.** (i) is map-generic (any (a, b) block map, checked on (3, 1),
(5, 1), and (3, -1) data). (ii) is deliberately 6-SPECIFIC and (iii) is
its own cousin gate: the same derivation on (5, 1) yields a ceiling
above the natural line instead of a deficit below it. On (3, -1) the
(ii) derivation runs verbatim (3x - 1 <= 3x < (10/3) x needs no floor at
all), so the deficit itself transports there -- correctly so: the
deficit constrains ascents and certifies no convergence, and 3n-1's
failure of convergence happens through its other cycles, not through
deficit-free ascents. This page claims no decrease of any potential;
(iv) is an inventory inequality. In particular no claim is made that the
quarter-bit gap suffices to absorb the additive entry channel of the
family line -- that is the regime-II search problem, not this page.

**Sharpness.** 7/4 trades sharpness for a single clean certificate: the true
off-base ceiling constant is log2(10/3), approached only by spans hugging the
value 3, and the effective constant at value floor m is log2(3 + 1/m), which
tightens toward log2 3 as the floor rises. The per-floor machinery in the
evidence certifies any such refinement by one integer comparison per draw (e.g.
rate <= 40/23 at floor 3, <= 8/5 at floor 81, always strictly above log2 3). No
claim is made that 1/4 bit per step is the best deficit; the
[[research/spine_potential/syracuse_wedge_price_l142/doors/sharper_per_floor_deficit/_index|sharper_per_floor_deficit]]
door holds the refinement program.

**Standing.** Proved (see
[[theory/spine_potential/L142_syracuse_wedge_price/_proof|_proof]]).
Machine evidence green in quick and full modes; the certificates, the
identity sweep on three maps, the deficit sweep, the zero-hit
natural-rate scan with its armed 5x+1 control, the reversal data, the
episode composition, and the per-floor certificate machinery are all
checked in exact integer arithmetic. Author-recorded at tier 0. An
independent fresh-context refutation review -- all four clauses
re-derived from scratch, with the per-floor draws recovered by an
independent smallest-exponent search (floor 3 admits both (7, 4) and
(40, 23), floor 81 admits 8/5, every draw strictly above log2 3); the
cleared span identity confirmed exactly on 62,105 spans across (3, 1)
orbits extended through the value 1, the (5, 1) orbit of 7, five (3, -1)
orbits including both nontrivial cycles, and negative seeds; the
deficit sweep over 670,599 off-base non-descending spans (all odd
seeds below 6000 plus the long-excursion champions) with zero
natural-rate coexistence hits; a self-designed extremal-tightness leg
(maximum attained 4e - 7p = -2 on that corpus, the certified boundary
4e = 7p - 1 never attained, maximum rate e/p = 27/17, comfortably
below log2(10/3)); a self-designed floor-parametric deficit bound
verified at floors 3, 5, 9, 27, and 81 with independently certified
draws; the positivity fence exhibited (the negative span at head -3
with p = 1, e = 3 violates the display, so the span definition's
positivity is load-bearing); the (5, 1) reversal on the orbit of 7
with growth on all 31,575 at-or-below-natural spans and the ceiling
on 77,599 off-base non-descending spans, the auto-kill gate inhabited
by 46,024 strictly-above-natural witnesses; the (3, -1) transport
holding on all non-descending spans with 515 demonstrably
non-convergent orbits coexisting; the composition (iv) re-run under
both the maximal-charge and tie-truncated bookings on 102,428 spans
(81,794 episode-carrying); a self-designed hypothesis-violation
battery in which each (iv) hypothesis dropped singly breaks exactly
as claimed; and three external evidence mutations caught -- is
described here as having failed to refute the claim; no report, grade
or verification record of that review is retained in this repository,
so it warrants no tier. The review's one evidence-precision finding is
folded in: the composition rig now evaluates the tie condition
at the exit block itself (the documented episode convention) rather
than accumulating it over the ride -- a change with no effect on any
booking in the corpus, since by the lock-in dichotomy of
[[theory/spine_potential/L112_germ_channel_lockin/_index|L112]] a divergence
at residual >= 1 can only occur at a tie. The declaration named in the
`lean:` field exists in the Lean corpus: the kernel packaging of all
four clauses (the map-generic identity in both its natural and
Z-typed forms, the deficit with forced-descent contrapositive, the
reversal -- growth, ceiling, and the orbit-of-7 witness -- and the
episode-budget composition) as the conjunction of eight named parts
in the claim folder's `Statement.lean`, proved in `Proof.lean` with
the Syracuse bridge and orbit-window pins in `Fidelity.lean`. It
passes the axiom audit (propext, Classical.choice, Quot.sound; no
sorry, no native_decide) and is written to render the whole statement,
but no independent whole-statement fidelity audit of it is retained in
this repository, so the kernel proof does not raise the tier. The claim
stands as author-recorded until a review record or a fidelity-audit
record and grade are filed under `evidence/verify/`.

**Area frame.** [[theory/spine_potential/_index|The spine_potential chapter
frames this claim as the family line's price side: the quarter-bit
deficit on non-descending spans, composed with L112's episode budget
into the LP hook]].

## Roadmap

- [x] All four clauses proved on
  [[theory/spine_potential/L142_syracuse_wedge_price/_proof|_proof]]; the
  kernel declaration `Collatz.L142.claim` (eight named parts) passes the
  axiom audit.
- [ ] Tier 2: needs a record filed under `evidence/verify/` of an
  independent whole-statement fidelity audit of `Collatz.L142.claim`
  against the statement of record -- the subject revision and paths, the
  reviewer's report with its verdict, a separate grader's grade, and the
  clean-checkout Lean gate run by a non-author at promotion. Until then
  the card is author-recorded at tier 0.
- [x] Machine evidence green in quick and full modes; the review's
  one evidence-precision finding (tie evaluation at the exit block)
  folded in with no booking changed.
- [x] Walled:
  [[research/spine_potential/syracuse_wedge_price_l142/doors/refute_boundary_hugging/_index|refute_boundary_hugging]],
  [[research/spine_potential/syracuse_wedge_price_l142/doors/cousin_transport/_index|cousin_transport]].
- [ ] Dormant refinement program:
  [[research/spine_potential/syracuse_wedge_price_l142/doors/sharper_per_floor_deficit/_index|sharper_per_floor_deficit]]
  -- 7/4 toward log2(10/3), or log2(3 + 1/m) at value floor m, one integer
  comparison per certified draw; waits on a consumer with a concrete demand.

**Next:**

1. Open the per-floor sharpening only on its stated condition: a
   regime-II obligation family whose feasibility margin fails at 7/4
   but closes at a sharper certified rate, arriving with its floor
   data.
2. Where the additive entry channel bites, test whether the
   quarter-bit gap can be widened -- the door's stated program, with
   the floor-occupancy decomposition kept exact.

## Research

Approaches and exploratory work concerning L142 are collected in
[[research/spine_potential/syracuse_wedge_price_l142/_index|its research collection]].
