---
name: research/spine_potential/no_divergent_orbit_l529/leads/cs_r_renormalization
desc: |
  Lead (reformulation): CS-R -- L529-critical is equivalent, modulo
  two mintable bridges, to: for every drifted-Beatty placement
  a_i = floor(i log2 3) - delta_i (delta -> inf, summable 2^{-delta},
  delta = o(i)), Sigma 2^{a_i} 3^{-(i+1)} is never a negative rational
  integer. The D5 shift law at CF convergents is exact and verified;
  the scalar two-block transfer frame FAILED its pre-registered
  falsifier, re-based to an explicit Ostrowski substitution operator
  (phase, drift, precision lift). Tier 0.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-08-01T01:00:00Z
updated: 2026-10-07T21:15:28Z
---

# research/spine_potential/no_divergent_orbit_l529/leads/cs_r_renormalization

[[research/spine_potential/no_divergent_orbit_l529/leads/_index|..]]

***

**Status: open.** Tier-0 throughout; a reformulation lead in contract
form. The computations reported below (D5, the fired falsifier, the
drifted word) are author-recorded; no evidence is retained beside this
page. The critical-density stratum is the score-critical boundary of
E -- placements at density 1/log2 3 with vanishing-relative drift --
where neither the linear strata's instruments nor the sub-linear
band's ladder reach.

## CS-R (the statement)

Let alpha = log2 3. For every strictly increasing (a_i) in Z_{>=0} --
written a_i = floor(i alpha) - delta_i -- with delta_i -> +infinity,
Sigma_i 2^{-delta_i} < infinity, and delta_i = o(i): the 2-adic
integer Sigma_i 2^{a_i} 3^{-(i+1)} is not a negative rational integer.
Equivalently: nu(w) is not a positive integer; equivalently the digit
tape of the partial-sum process is not eventually all-ones;
equivalently the nondecreasing walk R_N jumps infinitely often.

**Implication direction.** EQUIVALENT to L529-critical (L529 restricted
to the critical stratum) modulo the two bridges below, and strictly
WEAKER than L529 whole: L529 = CS-R + emptiness of the linear/interior
score band of E (the interior is the
[[research/spine_potential/no_divergent_orbit_l529/routes/entry_ceiling_ladder/_index|entry_ceiling_ladder]]'s
pricing ground). Nothing here serves L526: periodic words have linear
or negative score, outside the class by construction.

**Bridge obligation, stated exactly (two mints, both compositions of
held rows; until they land the equivalence is a tier-0 composition and
any assessment of it must include the bridges).**

- **B-a (word <-> seed; the realization bridge).** nu(w) is a positive
  integer iff a positive integer realizes w, and then that integer's
  orbit follows w. Held inputs: L260(T1) (tier 0, read live; per-hop
  unique lift) + L601's proposition (tier 0); the composition is the
  cylinder equivalence recorded on
  [[research/spine_potential/no_divergent_orbit_l529/leads/dual_completion_demand_law/_index|dual_completion_demand_law]].
  Remaining work: one mintable row, one page of held-input assembly.
- **B-b (the E-narrowing; divergence -> the class).** Every divergent
  orbit's word lies in E; every realized E-word's realizer diverges.
  Held inputs: L683 (tier 0, read live) + L146(P3)/L147(c) (tier 0) +
  the elementary product identity; the composition is
  [[research/spine_potential/no_divergent_orbit_l529/leads/realized_score_dichotomy/_index|realized_score_dichotomy]]
  (tier 0), whose own map names this mint as its gap. Remaining
  work: one mintable row.

Given B-a + B-b at tier, CS-R <=> L529-critical with no residue: a
divergent critical orbit is an admissible CS-R datum with nu(w) = its
seed; conversely an admissible word with nu(w) = n > 0 is realized by
n, and theta -> infinity with summable deficit forces
x_N = 2^{theta_N}(n + S_N) -> infinity.

## The exact algebra that stands (D5 and the semigroup law)

The CF-denominator shift law D5 is exact and machine-verified: for a
CF convergent (p, q) of alpha, the coefficient shift modulo 2^m acts
as u -> 3^{-q} u with the conductor expression -eps D^{-1} valid in
its certified window m <= p, the placement displacement a_{i+q} - a_i
carried exactly. Verified at six certified convergents with mutation
control, and re-verified exactly at (8,5) (conductor D = 13) and
(19,12) (D = 7153) at every stated bit through 64, in both pure and
drifted critical words at 256 placement phases; the conductor
expression fails at precision p + 1 exactly as the window predicts. A
correctly indexed, phase-carrying composition law also holds: two
(8,5)-blocks compose to counter shift 10 at nominal scale 16, and
composing (8,5) with (19,12) targets (27,17).

## The renormalization frame, re-based (the fired falsifier)

The frame's pre-registered falsifier -- "if the exact one-block
transfer operator at (8,5) fails to compose (the two-block law does
not telescope into the (19,12) law), the renormalization frame is dead
as posed and the leg must be re-based" -- FIRED on exact arithmetic:
the true CF recurrence is (19,12) = 2 (8,5) + (3,2), a THREE-factor
composition with only three common certified conductor bits, and the
two-block coefficient at i = 0, m = 19 is 335257 against the (19,12)
coefficient 95505 (the invalid 19-bit conductor extrapolation gives
304025, also wrong). The two-factor repair (8,5) + (11,7) composes,
but (11,7) is not a CF convergent.

What died is the SCALAR TWO-BLOCK PHRASE, not the renormalization
idea: D5 and the phase-carrying semigroup law survive intact. The
re-based object -- the lead's posed sub-problem -- is an explicit
OSTROWSKI SUBSTITUTION OPERATOR carrying, as state, the substitution
word (the CF recurrence's factor sequence), the rotation phase, the
drift state, and a precision-lift rule; without all four the claimed
operator is underspecified rather than a renormalization theorem.

## The war (the frozen-phase target)

The reformulation's terminal demand: a theorem reading the ascent law
plus summable deficit against the CF-block transfer and producing, for
every admissible drift and every n, infinitely many scales m at which
the frozen phase of the partial sums differs from the all-ones coset.
The drift side has exact structure to consume: the ascent law slaves
drift-ascents to the Sturmian long letters (no two consecutive short
letters, since 2 alpha > 3 by 3^2 > 2^3), and an explicit admissible
drifted word exists in closed form -- delta_{i+1} =
min(tau_{i+1}, delta_i + b_i - 1) with tau_i = 2 floor(log2(i+1)) --
with delta in [tau - 3, tau] always and [tau - 2, tau] from i >= 4,
giving the summable majorant 2^{-delta_i} < 32/(i+1)^2 (exact
verification at 8,192 placements; the pure balanced placements by
contrast have 0 <= theta_i < 1 with linearly divergent deficit sum --
outside E entirely). The import site -- a 2-adic spectral cocycle over
the Ostrowski renormalization -- has no occupant in print (searched
empty); the structured-drift flank (twisted Hecke-Mahler slices at the
2-adic point) is per-slice strictly stronger but its needed
2-adic-point Mahler input is print-unconfirmed, a verification owed
before it is relied on.

## Map (the critical-stratum kill)

1. HELD -- L683 + L146(P3) + L147(c) + L260(T1) (tiers read live: 0,
   0, 0, 0; scopes as the rows state them). The entire held substrate
   of the two bridges: FLOOR forces the summable deficit on divergent
   orbits; the deposit identity makes theta/S_N exact; the side law
   forces HOME on eventually-periodic words; per-hop unique lift gives
   the cylinder equivalence's step. The link buys: every object in
   CS-R is defined and exact, and every divergent critical orbit is an
   admissible CS-R datum.
2. GAP (small; two mints) -- B-a and B-b as claims of record (owners:
   offered upward; B-b is realized_score_dichotomy's own map gap, B-a
   the fourth-lane composition on dual_completion_demand_law's
   evidence). First construction step: file B-b verbatim from the
   dichotomy page. Delivered: CS-R <=> L529-critical exactly.
3. GAP (the war; owner: the L529 program) -- the frozen-phase theorem
   for the 2-adic-twisted deposit sums per admissible word. First
   construction step, RE-BASED per the fired falsifier above: specify
   the Ostrowski substitution operator (substitution word, phase,
   drift state, precision lift) and verify its composition law
   machine-exactly at the (3,2)/(8,5)/(19,12) factor chain before any
   spectral statement is posed on it.
4. GAP (the flank; optional accelerator) -- structured-drift slices
   via twisted Hecke-Mahler at the 2-adic point (owner:
   [[research/spine_potential/g1_tower_kill_l527/routes/sturmian_corridor_annex/_index|sturmian_corridor_annex]]'s
   holder, under its drifted-class sharpening: pure-Sturmian ground is
   bridge ground, only DRIFTED slices are new). What must exist: the
   drifted functional system plus the print-unconfirmed 2-adic-point
   Mahler input. Delivered: stratum slices annexed independently of
   link 3; never the free class.

Composed warrant: link 1 held; every other link gap -- the map
warrants nothing about the target while any gap stands.

## Lens

Sign-site: the +1 enters as the deposit terms themselves -- each
2^{a_i} 3^{-(i+1)} is the L146(P3) deposit of one odd step, normalized
(rho <- 3 rho + 2^e; the term is the 2^e) -- and as the demanded
terminal carry coset: at c = -1 every term negates, nu^-(w) = +Sigma,
and the realization target flips from "tape eventually all-ones"
(encoding -n) to "eventually all-zeros" (encoding +n). The demanded
terminal coset IS the consumed sign. Twin: on the o(i) stratum the
statement may hold at both signs and that is legal (divergence-only
conclusion); the twin's standing countermodels sit OUTSIDE the
stratum, exactly and verifiably -- the twin 17-cycle's word is
periodic with linear score (3^7 > 2^11), and the symmetric two-sided
variant on ALL of E is FALSE at c = -1, witnessed by that word (its
sum is +17, tape all-zeros above bit 4). The o(i) restriction is the
exact fence separating the sign-symmetric-safe stratum from the
E-interior where the twin's periodic realizers live; any extension
beyond o(i) must re-spend the sign. Ghost: CS-R quantifies over words
and consumes realization through B-a -- seed integrality, an input of the
kind L34 (tier 1, read live) shows any no-divergence proof must
consume, which genuine T has and the ghost ray lacks -- and B-b additionally consumes L683's reciprocals of actual orbit
integers; the constant-itinerary ghost has no seed series and
satisfies no clause. Creature/covariance: not a single-conductor
residue statement (the constants are the whole CF fan); the creature
lives at a periodic word, outside the class; no bounded-storage claim
is made; pure walk statistics are consumed nowhere.
