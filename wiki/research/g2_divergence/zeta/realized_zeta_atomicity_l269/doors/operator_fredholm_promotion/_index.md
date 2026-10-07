---
name: research/g2_divergence/zeta/realized_zeta_atomicity_l269/doors/operator_fredholm_promotion
desc: |
  Dormant door on L269: promote the finite exact determinant
  packaging to a genuine operator/Fredholm build with analytic
  truncation control ("floors from zeros alone"). Dormant because
  a build stalls at the landing-equidistribution gap or smuggles
  per-word Diophantine input. Three checkable revival conditions
  are recorded.
tags: []
sources: []
status: dormant
created: 2026-07-23T23:10:00Z
updated: 2026-10-07T22:34:07Z
---

# research/g2_divergence/zeta/realized_zeta_atomicity_l269/doors/operator_fredholm_promotion

[[research/g2_divergence/zeta/realized_zeta_atomicity_l269/doors/_index|..]]

***

**The idea.** L269(d) exhibits the truncated realization zeta as
det(I - B_c) of a finite weighted automaton -- exact, at any depth.
The natural analytic program is to promote this to an actual
transfer operator whose Fredholm determinant *is* the untruncated
zeta, with a truncation-error theorem strong enough that spectral
information ("zeros") yields cycle-exclusion floors. On record is a
serious assessment of this program, not an attempt at the build itself:
the build was deliberately not started, because the assessment shows
where it must stall.

**Why dormant, not open.** The truncation error of the associated
explicit formula reduces *exactly* to a 2-adic window-landing count
of the 2^A branch fixed points x_d(V) mod 2^j (the EF-reduction
claim of this theme,
[[theory/g2_divergence/zeta/L270_ef_reduction_window_landing/_index|L270]]).
Nothing analytic is lost in that reduction, so an operator
build adds no information: whatever the determinant machinery would
need is already visible as one arithmetic quantity, and its control
beyond the proved elementary cutoff is (i) an equidistribution
statement about the fixed-point family at the middle-range 2-power
levels L < j < j*(A, L) (L440's cutoff, j*(A, L) ~ L + 1 + A log2 3),
which contain the measured collapse point j ~ A + L, and (ii) once
A is large relative to L, a bound on landings from the near-critical
cells |2^A - 3^k| < 3^k 2^{A-L-1} -- where that condition binds
(A - L - 1 negative enough) these are continued-fraction convergent
cells of log2 3, i.e. Diophantine (linear-forms/convergent-gap)
territory that this lane deliberately does not import per-word; for
A >= L + 1, the scaling regime A >> L included, the condition admits
every k with 3^k (1 + 2^{A-L-1}) > 2^A and no longer selects
convergent cells. A build would either stall at (i) or
smuggle (ii); both paths are judged dead. The door is dormant
rather than walled because the assessment leaves specific, checkable
revival conditions below -- the program is parked behind them, not
barred; a walling here would be a prose judgment the recorded
assessment supports but does not compel. One adjacent channel IS
closed: the Berg-Meinardus functional-equation route remains closed
as a re-encoding -- it re-expresses the same window-landing
quantity and supplies no new control, so it is not a fourth revival
condition.

**Revival conditions (specific and checkable).** Any one of:

1. A proved discrepancy/equidistribution theorem with power savings
   for the family {x_d(V) mod 2^j : V in {0, 1}^A} at levels
   L < j < j*(A, L) -- this converts the *measured* sharp collapse
   of window landings at j ~ A + L into a theorem and licenses the
   determinant's truncation control directly.
2. Convergent-gap bounds strong enough to bound the near-critical
   cell inventory where the cell condition binds (the far-support
   cardinality); the EF-reduction claim's support bound states
   exactly which cells qualify, and for A >= L + 1 it admits every
   k with 3^k (1 + 2^{A-L-1}) > 2^A, so there the far term needs a
   bound beyond the cell inventory.
3. A below-radius-one rigidity theorem for integer power series with
   ratio set {1/2} union (3, 4] -- a boundary statement that belongs
   to the generating-function lane (see
   [[theory/g2_divergence/gf/L180_pinning_package/_index|L180]]'s
   below-radius-one door for the adjacent recorded idea), not to
   this one; recorded here because it was the named alternative
   revival channel.

**Interface meanwhile.** No operator machinery is needed to consume
future progress: a Diophantine result on near-critical cells
converts directly into truncation control for the realization zeta
through the EF-reduction claim's window-landing interface.
