---
name: research/g2_divergence/carry_deep_sat_reduction_l396/doors/survivor_gate
desc: |
  Open door: the reduction's second gate targets a survivor
  CLASS (R_S, Q_S, {s_2(x+1) <= S} all pass both fences --
  uniqueness is refuted); the two fundable slots are the gate
  lemma and the sigma-indexed census statement. Design the gate
  against the class, not against R_S alone.
tags: []
sources: []
status: open
created: 2026-07-24T12:10:00Z
updated: 2026-10-07T20:46:37Z
---

# research/g2_divergence/carry_deep_sat_reduction_l396/doors/survivor_gate

[[research/g2_divergence/carry_deep_sat_reduction_l396/doors/_index|..]]

***

**Status: open.** On 2026-10-07 the window trilemma's citation was
corrected from L566's statement, which no longer quotes it, to L540.

**The gap.** The reduction's second gate wants a window
instrument surviving both of the carrier's fences. The original
proposal named R_S as THE survivor; the repair refuted
uniqueness -- the run-count windows Q_S and the digit-sum class
{s_2(x+1) <= S} pass both fences too. So the gate's true target
is a survivor CLASS, and any instrument built on R_S alone
over-commits.

**Ways in.** The two fundable slots the source board names: the
gate lemma (the survivor-class window statement, designed against
all three known members at once) and the sigma-indexed census
statement over the corrected law (D(sigma) = 1 + R(sigma)
corrected at sigma = 6 by census -- the correction is a warning
that the census, not the closed form, is authoritative). The
CARRY window trilemma, filed as
[[theory/g2_divergence/L540_carry_window_trilemma/_index|L540]] (open:
its statement is quoted, with no proof in this tree; the superseded statement of
[[theory/g2_divergence/L566_carry_four_gap_reduction/_index|L566]] quoted it,
the re-scoped one does not), fences what no window can do -- the gate
must respect it: by L540(c) the trivial cycle sits inside every depth
window, so the instrument's payoff is structure transport, never a
direct kill.
