---
name: g2_divergence/zeta/L270_ef_reduction_window_landing/doors/f_bound_deep_regime
desc: |
  Open door on L270: any bound on the far term F_d in the A >> L
  regime, where near-critical cells |2^A - 3^k| < 3^k 2^{A-L-1}
  activate. The support is exactly the convergent cells of log2 3,
  so the honest route is to consume a Diophantine convergent-gap
  bound on the cell inventory through L270's interface; proving one
  inside this lane would be linear-forms-in-logarithms creep.
tags: []
sources: []
status: open
created: 2026-07-23T23:25:00Z
updated: 2026-07-23T23:25:00Z
---

# g2_divergence/zeta/L270_ef_reduction_window_landing/doors/f_bound_deep_regime

[[g2_divergence/zeta/L270_ef_reduction_window_landing/doors/_index|..]]

***

**The gap.** L270 (b)(iii) proves WHERE the far term lives -- only
on near-critical cells |2^A - 3^k| < 3^k 2^{A-L-1} -- and that it
vanishes identically whenever no cell qualifies (verified for all
A <= 12 at L = 16). It proves NO bound on F_d once cells activate,
which happens exactly in the scaling regime A >> L that any
analytic program over the realization zeta (continuation, zero-free
regions, growth of the truncated determinant) would need.

**The interface this door guards.** The citable form: the EF
truncation error at (A, L) is the window-landing count of the
branch fixed points, and beyond the proved near cutoff its support
is confined to the near-critical cells. So a Diophantine result
bounding the near-critical cell inventory uniformly in A -- a
convergent-gap statement about how often and how tightly 3^k can
approach 2^A, i.e. about the continued-fraction convergents of
log2 3 -- converts DIRECTLY into truncation control for the zeta of
[[g2_divergence/zeta/L269_realized_zeta_atomicity/_index|L269]]
through L270 (a): no operator machinery is needed to consume it.
L270 (b)(iii) states exactly which cells qualify, so the demand on
the Diophantine side is precise.

**The named risk.** The convergents of log2 3 are linear-forms-in-logarithms
territory. Proving the cell-inventory bound from within this lane would smuggle
Baker-type input per word -- the creep this lane's design deliberately excludes,
since it would collapse the reformulation into the Diophantine chain it was
built to stand apart from. The honest shape is one-directional: the bound is
produced in a Diophantine lane and consumed here through the interface. (The
same discipline is why
[[g2_divergence/zeta/L440_truncated_explicit_formula/doors/middle_range_decay/_index|middle_range_decay]]
warns against |Delta(V) y - d C(V)| lower-bound routes.)

**Program context.** This bound is the second named revival condition of the
dormant operator/Fredholm door
[[g2_divergence/zeta/L269_realized_zeta_atomicity/doors/operator_fredholm_promotion/_index|operator_fredholm_promotion]];
together with the equidistribution bound of
[[g2_divergence/zeta/L270_ef_reduction_window_landing/doors/sharp_g_collapse/_index|sharp_g_collapse]]
it is what separates the proved A <= L truncation-error theorem from one strong
enough to support analytic continuation.

**Status: open.** Open for the consuming direction (state the cell
inventory needed and wait for Diophantine input through the
interface); walled for the in-lane proving direction by the named
creep risk, which is a design rule rather than a theorem -- hence
recorded as open with the warning attached.
