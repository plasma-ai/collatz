---
name: theory/models_computation/L9565_record_exit_clocks
desc: "Exact record renewal and first-exit crossing clocks, with their global limsup and fixed-orbit rate interfaces."
tags: []
sources: []
id: L9565
statement: |
  For the positive 3x+1 shortcut map let D(y) be the maximum length
  of a path with all proper vertices below its endpoint y, including length zero.
  Let f(r)>r be the first subsequent strict record of r, when it exists,
  and ell(r) its time. Let H(Y) be the maximum first exit time from [1,Y),
  over escaping positive integer starts, or zero if none exits. Then
  D(y)=max({0} union {D(r)+ell(r):f(r)=y}) and
  H(Y)=max({0} union {D(r)+ell(r):r<Y<=f(r)}).
  For integer Y>=2, D(Y)<=H(Y)<=max_(Y<=z<3Y/2) D(z), and the global
  limsup of H(Y)/log2 Y equals that of D(y)/log2 y.
  Moreover D(y)=0 for y not 2 modulo 3 and D(y)=1 for y=2 or 5 modulo 9.
  On any fixed divergent positive integer orbit, for C>0, infinitely many
  records with tau<=C log2 R, unbounded cutoffs with first exit time
  n_x(Y)<=C log2 Y, and infinitely many times with x_n>=2^(n/C) are equivalent.
  The three corresponding logarithmic limsup rates are equal; equality of the
  rate with 1/C alone is not asserted to imply attainment of that boundary.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T14:40:00Z
updated: 2026-10-28T14:54:46Z
---

# theory/models_computation/L9565_record_exit_clocks

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9565_record_exit_clocks/_proof|_proof]]: Exact record renewal and first-exit crossing clocks, with their global limsup and fixed-orbit rate interfaces.

***

**Standing.** Author-recorded theorem, tier 0; no independent review or Lean verification.

Read the [complete argument](_proof.md).

The [[research/record_depth_duality/escaping_images/record_clocks/_index|record-clock sketch]] states the complete conditional boundedness argument and its gaps. Its [[research/record_depth_duality/escaping_images/record_clocks/evidence/_index|executable evidence]] reconstructs the finite witnesses; it does not prove a uniform bound.

## Roadmap

The stated result is proved at author standing. The research sketch identifies the uniform hypotheses it does not supply.
