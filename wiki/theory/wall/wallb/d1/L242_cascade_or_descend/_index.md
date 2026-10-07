---
name: theory/wall/wallb/d1/L242_cascade_or_descend
desc: |
  L242 (cascade-or-descend): on every off-base pd window exactly
  one of descent (Delta R_A1 < 0, certified by an integer power
  comparison) or a ledger-funded window (8 O log2(10/3) +
  5 Delta v >= 8N with 3 Delta v <= 2N). Persistent funded escape
  is forced into a linear checkpoint-depth tower fed through
  exactly two channels (tail-loud climbs, ladder-mode arrivals) —
  the residual object of the named gap L65(iii), with exact
  constants. Proved; map: T, q = 3 only.
tags: []
sources: []
id: L242
statement: |
  q = 3 throughout; no general-q claim. T is the 2-branch map
  T(x) = (3x+1)/2 for odd x, x/2 for even x (the shared tools
  package fixes the definitions); pd/fd, P, D3, Delta v, and the
  lemma labels OL0-OL4, OL7 are L241's; R_A1(x) = log2 x +
  (5/24) D3(x) (its admission record is L194's terrain, consumed
  as a definition). CASCADE-OR-DESCEND: let an integral T-orbit
  have all odd points >= 3 on the window between two pd times s
  and s + N (an OFF-BASE pd window; O odd steps; Delta v the
  checkpoint depth change). Then EXACTLY ONE of:
  (a) DESCENT: Delta R_A1 < 0 across the window — CERTIFIED
  whenever 10^{24O} 2^{15 Delta v} < 3^{24O} 2^{24N} (L241
  OL3(i)); or
  (b) LEDGER-FUNDED WINDOW: Delta R_A1 >= 0, and then
  8 O log2(10/3) + 5 Delta v >= 8N with 3 Delta v <= 2N (OL3(ii)
  with OL1 — the funding is real and budgeted).
  Along any orbit whose odd points stay >= 3 forever (an orbit
  entering the base region has already descended), pd times recur
  forever (OL0), and:
  (1) DENSITY HORN: a ledger-funded window with Delta v <= 0 has
  odd density O/N >= delta*_3 = 1/log2(10/3), and
  >= delta*_41 = 1/log2(124/41) when its odd points are >= 41;
  delta*_41 < 1/L3 by the certified ladder.
  (2) DEPTH-GROWTH HORN (anchored): fix a pd time s; if
  ledger-funded windows [s, s + N_i] occur for N_i -> infinity
  with densities O_i/N_i <= delta < delta*_3, then
  v_2(x_{s+N_i}+1) >= v_2(x_s+1) + (8/5)(1 - delta log2(10/3)) N_i:
  checkpoint depths grow LINEARLY along the funding windows.
  Non-vacuity range: by (b) and OL1 the rate never exceeds the
  2/3 cap, so funded windows exist only at densities
  >= 7/(12 log2(10/3)); equality-saturated steps are boundary
  ties by OL1's equality analysis.
  (3) THE NAMED OBJECT: every integral orbit on which R_A1 fails
  to descend persistently across pd checkpoints (at any density
  bounded below delta*_3) is a LINEAR CHECKPOINT-DEPTH TOWER:
  v_2(x_{t_i}+1) -> infinity along the funding windows at a
  linear rate pinned between (8/5)(1 - delta log2(10/3)) and the
  OL1 cap 2/3 per step — the orbit runs arbitrarily deep into
  germ(-1) congruence classes at linear frequency. By the
  positive-hop dichotomy (L241 OL7), for consecutive-pd hops whose
  points are all >= 41, the funding flows through EXACTLY TWO
  channels:
  (ch-1) TAIL-LOUD climbs (fd-approach funding), whose
  dominant-entry depths escalate at ratio >= 5/3 + 2/(3t) per
  stage (OL4); (ch-2) LADDER-MODE arrivals (O <= 1,
  Delta v >= +1 hops: strictly-pd starts funding one-deeper
  arrivals; realized, e.g. 121 -> 182 -> 91). Both channels are
  germ(-1) arrival-depth modes: the tower is an object living
  exactly in the named gap L65(iii) (arrival-depth tracking at
  the expanding germ), forced here with exact constants
  (delta*_B, the 2/3 cap, 5/3 on ch-1).
  THE CONDITIONAL SCOPE IS PART OF THE STATEMENT: descent is
  claimed only under (a)'s certificate or horn (1)'s density
  reading — no unconditional descent claim. Horn (2) is ANCHORED
  by its own words (the windows share the fixed left endpoint s)
  and horn (3)'s "persistently" inherits that carrier. The
  theorem FORCES the shape of any escape from R_A1-descent; it
  does NOT prove the tower unrealizable — that is the named gap
  L65(iii), open. Every quantitative leg is machine-checked in
  exact integer arithmetic by this claim's evidence
  [map: T, q = 3]
status: proved
tier: 0
depends_on: [L241]
created: 2026-07-24T00:45:00Z
updated: 2026-10-07T22:44:27Z
---

# theory/wall/wallb/d1/L242_cascade_or_descend

[[theory/wall/wallb/d1/_index|..]]

[[theory/wall/wallb/d1/L242_cascade_or_descend/_proof|_proof]]: Proof of L242 (cascade-or-descend): the (a)/(b) dichotomy from
OL3's certified-descent and forced-ledger legs, horn (1) from
the density legs, horn (2) by rearranging the funded display
under a density cap with the OL1 non-vacuity floor, horn (3)
by telescoping funded windows over consecutive-pd hops and
sorting every positive hop with OL7 (escalation constant OL4).

[[theory/wall/wallb/d1/L242_cascade_or_descend/evidence/_index|evidence/]]: Machine evidence for L242: the (a)/(b) dichotomy and
certified-descent soundness on off-base pd windows, the horn
(1) density legs, horn (2) exactness with the non-vacuity
floor, the horn (3) channel split with both witnesses, and an
in-vivo ~2^181 window. Exact integers everywhere. Quick ~1 s,
full ~4 s, exit 0 = green.

***

**Significance.** The prepayment ledger read as a forced dichotomy on
integral orbits — the door-1 program's named forced-consequence
theorem. [[theory/wall/wallb/d1/L241_prepayment_ledger/_index|L241]] prices
the candidate R_A1 at its own checkpoints; this claim converts that
pricing into an exhaustive case split: every off-base pd window either
descends (with an integer-certified criterion) or is a funded window
obeying an exact density-plus-depth inequality inside the OL1 budget.
Iterated, the split leaves persistent non-descent exactly one shape —
a linear checkpoint-depth tower funded through the two OL7 channels —
and thereby names the residual object of the whole ledger theory with
its exact constants (delta*_B, the 2/3 checkpoint cap, the 5/3
escalation). The value of the theorem is the localization: nothing
about divergence is decided, but any escape must run arbitrarily deep
into germ(-1) congruence classes at linear frequency, which is
precisely the object the named gap L65(iii) (arrival-depth tracking
at the expanding germ, the entry-tracking gap of
[[theory/wall/foundations/L65_shadow_episode_structure/_index|L65]]) was
reserved for.

**Conventions.** T-steps throughout; checkpoints are pd times;
Delta v across a window is the change in v_2(x+1) between its pd
endpoints. "Funded" always means Delta R_A1 >= 0 (ledger response),
never value increase — the ladder witness 121 -> 182 -> 91 is
value-decreasing and funded. delta*_B stands for either ladder
constant (delta*_3 off-base, delta*_41 at points >= 41). Every
committed sign decision is an integer power comparison; the evidence
carries no floats.

**Scope.** q = 3, integral T-orbits, the door-1 committed domain. The
off-base hypothesis (odd points >= 3) and the >= 41 all-points floor
in horn (3)'s channel split are load-bearing: the hop 3 -> 5 is funded
with neither channel available, so the floor cannot be dropped (it
entered the horn's statement text in a recorded repair, having
previously been carried in the proof only — the repaired form
is the statement). The anchored reading of horn (2) is part of the
committed content (a recorded annotation): the lock-pinch
theorem of the door-1 lock lane — independently re-exercised by
L261's evidence — shows anchored funded windows at density
< delta*_3 have BOUNDED length on divergent orbits, so horn (2)'s
N_i -> infinity hypothesis is unrealizable there and the tower, in
the anchored reading, never runs at scale on a divergent orbit. Every
display stays true as stated (each finite funded window obeys horn
(2)'s inequality). The surviving carriers of the tower object are (a)
moving/re-anchored funded windows, each priced at its own start, and
(b) non-divergent orbits with odd points >= 3 forever — eventually
nontrivial cycles, G0 terrain outside this door's lane.

**Area frame.** [[theory/wall/_index|The wall chapter's grading of obstruction
against residue: nothing about divergence is decided, but persistent
funded escape is forced into one named shape — the linear
checkpoint-depth tower fed through exactly two channels — so the
chapter's honest residual object carries exact constants instead of a
vague gap]].

**Standing.** Proved (see [_proof.md](_proof.md)); every inequality leg is
exercised by this claim's evidence in exact integer arithmetic, including an
in-vivo window at ~2^181 scale. Repair provenance, instructive and part of the
record: the first written form of horn (3) bridged funding to tail-loud climbs
through a false intermediate ("every funding window's odd steps are tail-loud"),
refuted by the machine check written for its review (ladder witness
121 -> 182 -> 91) and repaired before circulation with the two-channel dichotomy
L241 OL7 — the superseded sentence survives only in this note, never as
statement text. The honest scope is loud: the L65(ii)-form C-step budget is
satisfied WITH DEFINITE SLACK by the tower's tail-loud channel (the
engineered-prefix slack datum is carried with
[[research/wall/wallb/d1/prepayment_ledger_l241/doors/checkpoint_depth_tower/_index|L241's
tower door]]), so that budget cannot kill the tower; the binding budget is OL1's
own 2/3 checkpoint cap, inside which horn (2) pins the forced growth rate. Horn
(1)'s threshold delta*_B < 1/log2 3 sits strictly below the divergence-forced
density, so the dichotomy never contradicts a divergent orbit's arithmetic — it
localizes what such an orbit must do to the checkpoint ledger. The realizability
of the tower is the open door. On 2026-10-07 the statement's horn (3) channel
split was corrected from "for hops launched at points >= 41" to "for
consecutive-pd hops whose points are all >= 41", the hypothesis of L241 OL7 (its
statement and proof) and of this claim's evidence (check 5), a narrowing.
On 2026-10-07 the proof's horn (3) channel split was repaired: the OL7 sort now
names OL7's all-points hypothesis, and the step from a funded window to a
positive hop now excludes zero-response hops, which force an eventually
periodic orbit and so cannot occur on the tower.
On 2026-10-07 the statement's locator for the tower's named gap was
corrected from e2_8(iii), a label no page of this tree defines, to
L65(iii), the entry-tracking gap of L65 (unboundedly deep arrivals at an
expanding germ, here x_w = -1), as L241's statement was corrected.

## Roadmap

- [x] Proved as stated on L241's ledger: the (a)/(b) dichotomy, both
  horns, and the two-channel tower shape, every inequality leg
  machine-checked in exact integer arithmetic including an in-vivo
  ~2^181 window (quick ~1 s, full ~4 s, exit 0).
- [x] Tier 0, author-recorded; the false horn-(3) intermediate is
  disclosed with its machine refutation, and the >= 41 all-points
  floor entered the statement text in a recorded repair.
- [x] The anchored reading removes the anchored tower from divergent
  orbits (lock-pinch, re-exercised by L261's evidence), leaving
  moving/re-anchored windows and nontrivial-cycle orbits as the
  surviving carriers.
- [ ] Tower realizability —
  [[research/wall/wallb/d1/cascade_or_descend_l242/doors/tower_realizability/_index|tower_realizability]]
  — the theorem forces the shape but neither builds nor excludes it; the
  L65(iii) gap, shared with L241's tower door.

**Next:**
1. Attack the surviving carriers directly: moving/re-anchored funded
   windows priced afresh at each start — the anchored reading's
   bounded-length argument does not transfer, so the extension is
   the door's live edge.
2. Resolve the door thesis: does reading the germ(-1) arrival-depth
   sequence consume sign? The forced rate window and the two exact
   channels are the targets any answer must engage.
3. Hand the nontrivial-cycle carrier to G0 terrain explicitly — the
   tower on a cycle orbit is a cycle question, outside this lane.

## Research

Approaches and exploratory work concerning L242 are collected in
[[research/wall/wallb/d1/cascade_or_descend_l242/_index|its research collection]].
