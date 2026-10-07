---
name: research/wall/wallb/value_law/spine_growth_skeleton_l264/doors/spine_growth_mechanism
desc: |
  Open door: the spine-growth mechanism -- a closed form or
  growth law for B_u(r), equivalently the shortest-vector
  structure of the realized residue-class complex mod D_r. The
  increments wobble in {1, 2, 3, 4} with no period at r <= 7;
  the recorded program: rung-side ray/death analysis, deeper
  increment tables by state-deduped DP, the residue-only fence,
  and sign transport's limits.
tags: []
sources: []
status: open
created: 2026-07-24T00:20:00Z
updated: 2026-10-07T21:08:15Z
---

# research/wall/wallb/value_law/spine_growth_skeleton_l264/doors/spine_growth_mechanism

[[research/wall/wallb/value_law/spine_growth_skeleton_l264/doors/_index|..]]

***

**Target.** What arithmetic governs the increments dB_u(r) -- a
closed form or growth law for the spine budgets B_u(r). By the
box corollary the question is geometric: B_u(r) is the minimum
letter sum over realized words in the box [1, D_r]^r, so a growth
law is a shortest-vector statement about the realized
residue-class complex mod D_r. The value-law form is a standing
constraint on any answer: the r = 4, c = -1 entry tie means a
correct law reproduces the values E_fail(r) = min_u [e_u +
B~_u(r)] - s without ever resolving achiever ties. Success closes
the general-E collapse questions downstream: the c = +1 face is
exactly L254's INTO-5 vs INTO-1 comparison at discount 4, and a
growth law would decide the eq_tail_stabilization door of
[[theory/wall/wallb/value_law/L254_letter_residue_shift_invariance/_index|L254]].

**Why the box is not the answer.** The honest negative on the
claim page is a scoping fact for this door: the increments carry
no period tied to D_r in the visible window, so the residue box
is the SYMMETRY GROUP of the realized word set, not by itself the
governing law. The working prediction recorded here, refutable at
the first deep table: the increments are governed by magnitude
events -- rays of cheap letters dying on divisibility walls --
with the box only bounding where minima can sit.

**Program.**

- **Rung-side ray analysis.** At the trailing anchor the cheap
  direction is understood by ray death: letter-1 backward rays
  u_{j+1} = (2 u_j - c)/3 have fixed point x* = -c, so the c = +1
  ray descends and dies on a mod-3 divisibility wall (hard death
  at a q-divisible value, soft death where only the cheapest
  letter is barred) while the c = -1 ray rides the anchor
  forever. Run the same template at the frontier rungs: classify
  each rung's cheap-ray deaths and test whether the dB wobble
  aligns with death events. One portability bound is structural:
  rung trees carry NO loop edge (a self-loop q v + c = 2^e v
  forces v = 1, the anchor -- the dichotomy developed by the
  cycle-mechanism row
  [[theory/wall/wallb/value_law/L272_cycle_dichotomy_mechanism/_index|L272]]),
  so anchor-side coasting vocabulary needs rung-side redefinition
  before it transfers.
- **Depth extension.** The wobble question is data-starved at
  r <= 7. A state-deduped level DP (min budget per backward value
  per depth -- minima are preserved because letter sums are
  prefix-monotone) reaches depths near 28 at INTO-1 scale and
  should extend the dB tables far enough to expose or kill
  medium-period structure. Window honesty transfers: the r <= 7
  tables are shallow, and INTO-1 excursion phenomena with onsets
  near depth 15 and beyond must not be read into rung claims from
  the current window.
- **The residue-only fence.** At INTO-1, c = +1, it is a theorem
  (the congruence-relaxation blindness leg of L288) that no
  fixed-level 3-adic congruence argument certifies the chain-mean
  pricing -- residue data alone cannot see the optimum. That
  fence TRAVELS only as a warning: it is proved for INTO-1 and
  must be re-proved for INTO-u before it may be USED here; until
  then it directs effort toward magnitude/order data without
  barring anything.
- **Sign transport.** The anchored-census transport of
  [[theory/wall/wallk/L273_anchored_census_transport/_index|L273]]
  carries realized INTO-1 letter-pattern classes and every
  uncoupled read (order leg and value leg never joined on a rung
  label) from one sign to the other. It does not carry this door's
  object: L273's exhibit E2' records the spine tables B_u(r) as
  coupled reads whose increment profiles differ across signs even
  with rung labels abstracted, and the frontier law is the join
  read where transport fails. Mechanism work transports only
  through its uncoupled parts, so the spine budgets need work at
  both signs.

The deep-excursion legs of the same program -- the diagonal-break
terrain at INTO-1 and the post-break ledgers (L314, L324) -- are
separate claims outside this page's scope; their portability
bounds are noted above where they constrain rung-side work.

**Fence discipline.** Any candidate law must clear the page's own
data before it claims anything: reproduce the 14 in-window
E_fail values, pass through the r = 4, c = -1 tie on values, and
survive the parity-void cell B~_11(1). The width-law lesson of
[[theory/wall/wallb/value_law/L254_letter_residue_shift_invariance/_index|L254]]
stands: both closed-form width extrapolations died at depth 8
while every fenced value survived -- extrapolation is not a
route, mechanism is.

On 2026-10-07 the sign-transport item was corrected: it had said
L273 transports spine mechanism work between the signs, though
L273 excludes the spine tables as coupled reads.
