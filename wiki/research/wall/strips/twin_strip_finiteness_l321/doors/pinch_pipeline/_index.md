---
name: research/wall/strips/twin_strip_finiteness_l321/doors/pinch_pipeline
desc: |
  The pipeline "near-critical pinch + integrality force
  periodic-core structure, which schedule rigidity then kills" is
  vacuous at its first arrow: every periodic or
  eventually-periodic-core word drifts off-critical at rate
  o L3 - m != 0 per period (3^o != 2^m by parity) and exits every
  strip of width o(N) — the pinch class contains no periodic cores
  to rigidify. The repaired rigidity target is the width-L3
  mechanical/Sturmian stratum; its named want, an effective
  irrationality measure for L3, is met by L328, and its all-scale
  values form is carried at tier 0 by L583. Walled.
tags: []
sources: []
status: walled
created: 2026-07-24T03:20:00Z
updated: 2026-10-07T21:06:15Z
---

# research/wall/strips/twin_strip_finiteness_l321/doors/pinch_pipeline

[[research/wall/strips/twin_strip_finiteness_l321/doors/_index|..]]

***

**The route.** Show that the near-critical pinch (defect
O(log N / N)) plus integrality force periodic-core structure on any
surviving word; then schedule rigidity (L260) kills the periodic
cores, closing the face.

**Why it cannot work.** The pipeline is vacuous at its first arrow.
A word with an eventually periodic core, period m letters with o
ones, drifts delta by exactly o L3 - m per period, and o L3 - m is
never zero: 3^o = 2^m is impossible by parity. So |delta| grows
linearly along the core and every periodic or
eventually-periodic-core word exits every strip of width o(N) —
proved in the clause (v) argument of
[[theory/wall/strips/L321_twin_strip_finiteness/_index|L321]] (see
[_proof.md](../../../../../../theory/wall/strips/L321_twin_strip_finiteness/_proof.md)). The pinch class contains NO periodic
cores to rigidify, so the rigidity engine can never receive the
handoff: what schedule rigidity kills, the pinch never contains.
The walling brick is that drift clause, a theorem; both known twin
cycles exhibit it on schedule (drifts +2 L3 - 3 and +7 L3 - 11 per
period, certified positive by 3^2 > 2^3 and 3^7 > 2^11).

**The repaired target.** What actually lives at the bottom of the
pinch is not periodic: the boundary stratum at width exactly L3 is
the mechanical/Sturmian words of slope 1/L3 — zero-entropy,
aperiodic, and untouched by any periodic-core argument. Rigidifying
THAT stratum at all scales is the surviving formalization target,
and it needs an effective irrationality measure for L3 (a certified
lower bound on |o L3 - m| decaying polynomially in m); with one,
the per-scale near-periodicity bounds of the CF-ladder kind
([[theory/wall/wallb/d1/L261_cf_ladder/_index|L261]]) extend to the
all-scale statement. That target carries no claim weight here; it
is named so the walled route's residue is not lost.

**The needed measure, available in the corpus.** The named measure exists on this tree:
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328 records exactly
the asked-for object at tier 1 — EIM(14.3, 360, 1), the two-sided
strict certified bound |L3 - m/o| > 1/(360 o^14.3) for every m and
o >= 1, i.e. |o L3 - m| > 1/(360 o^13.3), no exceptional
denominator, with the CF-denominator control
q_(k+1) < 360 q_k^13.3 as its consumption interface]]. The
reopening condition is therefore not an unmet external want, and
the surviving target is already under attack in the lane consuming
that measure — the z lane:
[[theory/g2_divergence/z/L362_zk_fence_sentence/_index|L362 closes the
width-L3 stratum at TAIL level (no integral orbit tail realizes any
slope-1/L3 mechanical word, both signs, every intercept) — the
qualitative fence sentence, no effective content]];
[[theory/g2_divergence/z/L441_cf_lock_partial_closing_theorem/_index|L441's
Theorem L kills the canonical word (the gamma = 0 core only) at
every value scale b0 <= 23683 on the certified ladder]]; and
[[theory/g2_divergence/z/L363_rotation_constant_budget/_index|L363
discharges the rotation-constant budget at A = 3 strict, consuming
L328 as the budget's effectivity companion]]. One correction must
travel with this reassessment: the sentence above ("with one, the
per-scale bounds extend to the all-scale statement") misplaces what
the measure buys. A measure upper-bounds partial-quotient growth, so
it serves the availability arithmetic (taming monster partial
quotients, keeping the rung search computably bounded) and never
supplies a recurring CF-growth lower bound — the correction is
carried on
[[research/g2_divergence/z/cf_lock_partial_closing_theorem_l441/doors/r_a_canonical_availability/_index|L441's
availability door]]. The all-scale statement does not route through
that lower bound:
[[research/wall/wallb/d1/cf_ladder_l261/doors/g2z_all_scale/_index|L261's
g2z_all_scale door records the values form at every scale and every
intercept as carried by L583, with (R-a) rung availability and (R-b)
uniform-intercept timing both dissolved rather than proved, and cites
a measure only for upper bounds on partial-quotient growth]].
[[theory/g2_divergence/z/L583_canonical_word_values_form_all_scale/_index|L583]]
is author-recorded (tier 0, candidate proof); its independent
re-verification returned refuted-as-stated on a non-exit-determining
evidence leg and on the load-bearing tier-0 L346 occurrence step, with
the mathematical core surviving. What the all-scale rigidification
still costs is therefore a verified grade for L583; the M1
verification leg of the canonical-core composed closure
([[research/g2_divergence/z/rotation_constant_budget_l363/doors/m1_general_pair_debt/_index|L363's
m1_general_pair_debt door]]) is the debt of the earlier composed
route. On 2026-10-07 this paragraph was corrected: it had priced the
all-scale statement as the open (R-a) plus (R-b) residue plus M1.
Navigation only: nothing here moves this door's walled status or any
endpoint's standing.
