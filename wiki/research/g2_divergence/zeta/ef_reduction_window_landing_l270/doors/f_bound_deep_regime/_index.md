---
name: research/g2_divergence/zeta/ef_reduction_window_landing_l270/doors/f_bound_deep_regime
desc: |
  Open door on L270: any bound on the far term F_d once near-critical
  cells |2^A - 3^k| < 3^k 2^{A-L-1} activate (A large relative to L).
  Where that condition binds (A - L - 1 negative enough) the cells are
  convergent territory of log2 3, and the route is to consume a
  Diophantine convergent-gap bound on the cell inventory through L270's
  interface (proving one inside this lane would be
  linear-forms-in-logarithms creep); for A >= L + 1, the A >> L regime
  included, the condition admits every k with 3^k (1 + 2^{A-L-1}) > 2^A,
  and a convergent-gap bound no longer selects the cells.
tags: []
sources: []
status: open
created: 2026-07-23T23:25:00Z
updated: 2026-10-07T22:34:07Z
---

# research/g2_divergence/zeta/ef_reduction_window_landing_l270/doors/f_bound_deep_regime

[[research/g2_divergence/zeta/ef_reduction_window_landing_l270/doors/_index|..]]

***

**The gap.** L270 (b)(iii) proves WHERE the far term lives -- only
on near-critical cells |2^A - 3^k| < 3^k 2^{A-L-1} -- and that it
vanishes identically whenever no cell qualifies (verified for all
A <= 12 at L = 16). It proves NO bound on F_d once cells activate,
which happens once A is large relative to L and throughout the
scaling regime A >> L that any analytic program over the realization
zeta (continuation, zero-free regions, growth of the truncated
determinant) would need.

**The interface this door guards.** The citable form: the EF
truncation error at (A, L) is the window-landing count of the
branch fixed points, and beyond the proved near cutoff its support
is confined to the near-critical cells. So a Diophantine result
bounding the near-critical cell inventory uniformly in A -- a
convergent-gap statement about how often and how tightly 3^k can
approach 2^A, i.e. about the continued-fraction convergents of
log2 3 -- converts DIRECTLY into truncation control for the zeta of
[[theory/g2_divergence/zeta/L269_realized_zeta_atomicity/_index|L269]]
through L270 (a): no operator machinery is needed to consume it.
L270 (b)(iii) states exactly which cells qualify, so the demand on
the Diophantine side is precise. The convergent reading holds only
where the cell condition binds, with A - L - 1 negative enough (L270
_proof.md (iii)): for A >= L + 1 the condition admits every k with
3^k (1 + 2^{A-L-1}) > 2^A, so in the A >> L regime the active cells
are all k from a threshold up to A, not convergent cells, and a
convergent-gap bound does not by itself control F_d there.

**The named risk.** The convergents of log2 3 are linear-forms-in-logarithms
territory. Proving the cell-inventory bound from within this lane would smuggle
Baker-type input per word -- the creep this lane's design deliberately excludes,
since it would collapse the reformulation into the Diophantine chain it was
built to stand apart from. The honest shape is one-directional: the bound is
produced in a Diophantine lane and consumed here through the interface. (The
same discipline is why
[[research/g2_divergence/zeta/truncated_explicit_formula_l440/doors/middle_range_decay/_index|middle_range_decay]]
warns against |Delta(V) y - d C(V)| lower-bound routes.)

**The in-corpus sources.** Both demanded forms stand recorded in
this corpus's Diophantine lanes, unconsumed here.
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328 holds "how
tightly": the effective irrationality measure EIM(14.3, 360, 1)
for log2 3 -- two-sided, strict, every constant explicit -- lower
bounds the distance of k log2 3 from every integer A, hence the
cell margin 2^A - 3^k in absolute value; and it holds "how often"
in its equivalent CF-denominator control
q_(k+1) < 360 q_k^(133/10)]].
[[theory/g1_tower/L376_no_u1_return_pw/_index|L376's certified continued
fraction of log2 3 pins the exact inventory below its fence: max
quotient 55 through index 217, first exceedance a_218 = 100]].
Within the 202-term certified ladder,
[[theory/g0_cycles/L188_ostrowski_anchor_dichotomy/_index|L188's anchor
floors F(m), each exactly attained by convergent-difference
witnesses, price the per-k margins sharper]] -- for above-side
margins (2^A > 3^k) only, per that claim's stated scope; the
mirrored side of the cells is its dormant
[[research/g0_cycles/ostrowski_anchor_dichotomy_l188/doors/below_side_margins/_index|below_side_margins]]
door. The one-directional shape this door demands has a working
precedent:
[[theory/g2_divergence/div/L413_twin_dwell_cap/_index|L413 consumes L328
exactly this way -- the non-branching of its twin cut chain is
bought by lower bounds on the distance of q log2 3 from the
nearest integer, via L328 for all j >= 95, its provenance grade
traveling]]. None of this is itself a bound on F_d: converting
the measure into a cell-inventory count, where the cell condition
binds, is this door's open work, and a bound for A >= L + 1 needs
input beyond the cell inventory.

**Program context.** This bound is the second named revival condition of the
dormant operator/Fredholm door
[[research/g2_divergence/zeta/realized_zeta_atomicity_l269/doors/operator_fredholm_promotion/_index|operator_fredholm_promotion]];
together with the equidistribution bound of
[[research/g2_divergence/zeta/ef_reduction_window_landing_l270/doors/sharp_g_collapse/_index|sharp_g_collapse]]
it is what separates the proved A <= L truncation-error theorem from one strong
enough to support analytic continuation.

**Status: open.** Open for the consuming direction (state the cell
inventory needed and wait for Diophantine input through the
interface); walled for the in-lane proving direction by the named
creep risk, which is a design rule rather than a theorem -- hence
recorded as open with the warning attached.
