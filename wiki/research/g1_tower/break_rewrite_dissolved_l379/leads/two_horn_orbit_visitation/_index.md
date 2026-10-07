---
name: research/g1_tower/break_rewrite_dissolved_l379/leads/two_horn_orbit_visitation
desc: |
  Open lead: L379's break targets and the g2 kernel's F1 pointwise
  object are windowed positional-visitation events for ONE cyclic
  object -- the 2-orbit mod 3^n (2 a primitive root, so -1's
  <2>-coset IS the orbit; L561's M_n(k) reads its index-3 <8>
  sub-orbit) -- so one visitation law pays L527's break-ledger rate
  and the power-of-three face of L528's coset-minimum gate at once,
  with L567's priced index-3 descent the only seam between them (the
  gate's S-unit conductors still need transport); L561's full-period
  no-go transports -- both horns' floors must be windowed. Tier-0,
  not probed.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-07-28T09:00:00Z
updated: 2026-10-07T21:03:22Z
---

# research/g1_tower/break_rewrite_dissolved_l379/leads/two_horn_orbit_visitation

[[research/g1_tower/break_rewrite_dissolved_l379/leads/_index|..]]

***

**Status: open.**

**One cyclic object.** 2 is a primitive root modulo 3^d, so <2> is
the whole unit group mod 3^d and -1's <2>-coset is the 2-orbit
itself (-1 = 2^{3^{d-1}} mod 3^d; mod 9, 2^3 = 8). The claim's
break-ledger residual -- every break target satisfies
x' ≡ -2^{-v} (mod 3^d), so small break targets are small elements
of -1's <2>-coset, per
[[research/g1_tower/break_rewrite_dissolved_l379/doors/break_ledger/_index|the
break_ledger door's coset-minimum routing]] -- is therefore a
windowed positional-visitation question for the single cyclic
orbit {2^j mod 3^d}: the break target sits at orbit position
j = 3^{d-1} - v, and the ledger asks when the depth-word-determined
position windows carry a small representative. The g2 kernel side's
pointwise object is the SAME orbit's index-3 sub-orbit at the same
conductor family:
[[theory/g2_divergence/L561_coset_segment_dichotomy/_index|L561 computes
M_n(k) = rep_{3^n}(2^{-1} 8^{-k}) over the cube subgroup <8>, index
3 in <2>, with 2 a full primitive root mod 3^n]] -- the exponents
-1 - 3k walk one residue class mod 3 of the same 2-orbit -- and
[[theory/g2_divergence/L548_pointwise_strata_floor_repair/_index|L548's F1
identity places the kernel-pointwise end-class object, as an
identity and not an analogy, at exactly this conductor family,
3^{2k_1}]].

**Where it points.** One windowed positional-visitation law for the
2-orbit mod 3^n would pay both horns of
[[theory/spine_potential/L529_no_divergent_orbit/_index|L529's two-horn
divergence partition]] at once. On the G1 side it is the break
ledger: [[theory/g1_tower/L428_shared_break_ledger/_index|L428 files the
break ledger as a shared G0/G1 object, open on the divergent side
in its 2-adic coset form, with coset-minimum increments paying both
faces]], its named missing object is
[[research/g1_tower/shared_break_ledger_l428/doors/demand_rate_law/_index|the
demand-rate-law door]], and the spine prices it into
[[research/spine_potential/g1_tower_kill_l527/doors/break_ledger_rate/_index|L527's
break_ledger_rate door]]. On the G2 side it is the kernel-pointwise
gap at F1's power-of-three conductors, the face of the windowed
coset-minimum genre whose S-unit-conductor form is
[[research/spine_potential/g2_prime_top_density_kill_l528/doors/coset_minimum_gate/_index|L528's
coset_minimum_gate]]; reaching the gate itself also needs the
conductor transport that the identity_weld door records as the live
obstruction. The corpus prices these horn-by-horn; this lead records
that at power-of-three conductors one visitation law serves both.
The same law pays past the horns: the claim's break-ledger routing
transfers coset-minimum progress to
general-cycle kills through the fenced caps -- a G0 bonus riding
whatever the visitation law delivers.

**The transported no-go.** The identification carries a scope law
back across it, recorded on neither horn:
[[theory/g2_divergence/L561_coset_segment_dichotomy/_index|L561's clause (d)
proves the full-period minimum of the cube-coset family is the
constant 4 at every conductor 3^n with n >= 2 -- no conductor-growing
floor exists on complete periods]], and on the full <2>-orbit the no-go is
immediate (the orbit is the whole unit group, so unwindowed
positions attain 1). Read through the identification, the break
ledger's sought repulsion must be a windowed statement -- a floor
over the depth-word-realizable (d, v) positions inside the E1 band,
never over the free coset -- the same lesson
[[research/g1_tower/break_rewrite_dissolved_l379/doors/break_ledger/_index|the
break_ledger door]] records as "counting cannot close it", here with
its exact mirror fenced on the g2 horn by L561. A candidate
visitation law that prices complete periods prices nothing on
either side.

**The cheap leg.** Of the two bridges
[[theory/g2_divergence/L567_deep_funnel_identification/_index|L567 names
verbatim for its missing weld]] -- conductor transport from
3^{2k_1} toward
[[theory/g2_divergence/L568_coset_minimum_reduction/_index|L568's
S-unit-conductor family]], or an index-3 descent from <8> to <2> --
only the descent is needed here: both ends of this lead already
live at power-of-three conductors, so the S-unit transport leg
never enters. And the descent is already priced:
[[research/g2_divergence/deep_funnel_identification_l567/doors/identity_weld/_index|the
identity_weld door carries an author-recorded candidate mechanism
putting the <8>-to-<2> window comparison at a constant factor 4
under a stated edge hypothesis]] -- a constant-factor seam, not a
second asymptotic obstruction.

**In-tree tool.**
[[theory/wall/wallk/L564_backward_walk_duality_certificates/_index|L564's
backward-walk duality with the monotone-pruning completeness
lemma]] is the census machinery already shaped for this conductor
family: least representatives of surviving classes mod 3^tau,
monotone under left extension, exhaustive under threshold pruning
-- the natural probe engine for any candidate visitation law.

**Upgrade condition.** State the exact congruence identification of
the claim's break targets with windowed <2>-orbit events mod 3^d --
THEOREM U reduced mod 3^d (2^v x' = 3^d m - 1 ≡ -1), written
against the break_ledger door's routing paragraph -- and check it
against [[theory/g2_divergence/L561_coset_segment_dichotomy/_index|L561's
clause (e) dyadic-triadic carry duality]]
2^e M_n(k) = 1 + 3^n t: the two are mirror shapes
2^{exp} (small element) = -/+ 1 + 3^{cond} (mantissa), one per
sign. Two cheaper checks sharpen the record either way:
machine-check that the realizable (d, v) break windows and F1's
k_2 segments land in overlapping window regimes (disjoint regimes
would split the problem back into two), and transport the
full-period no-go to the break_ledger door as a rider, so the
approach carries its scope constraint where it enters. A verified
identification makes the index-3 descent the single seam between
the two areas, and promotes this lead to a route whose posed
sub-problem is the visitation law itself.
