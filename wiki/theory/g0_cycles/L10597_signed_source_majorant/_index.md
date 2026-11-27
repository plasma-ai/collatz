---
name: theory/g0_cycles/L10597_signed_source_majorant
desc: "Signed mixtures of actual rotation clocks give exact rank bounds; dyadic approximation succeeds conditionally for a nonsingular source matrix."
id: L10597
statement: |
  Use the positive source and rotation heights H of L10595, and
  put A_ij=2^(H^j_i). Let h be any integer height vector with
  v=e+Delta h>=1, q_i=2^h_i, and let y be its literal rational return.
  For any rational vector c, including signed c, with Ac>=q,
  y_i<=sum_j c_j A_ij x_(i+j)/q_i at every phase, strictly if Ac!=q.
  If A is nonsingular and max y<max x, rounding A^(-1)q to a sufficiently
  fine dyadic vector w_tilde and then adding
  delta=max(0,max_i(q_i-(A w_tilde)_i)) to coefficient zero gives a dyadic
  majorant whose normalized values are all below max x. Neither
  nonsingularity for every source, a uniform precision bound, full-D
  admission nor existence of a useful height profile is asserted.
status: proved
tier: 0
depends_on: ["L10595"]
created: 2026-10-28T21:01:12Z
updated: 2026-10-28T21:01:12Z
---

# theory/g0_cycles/L10597_signed_source_majorant

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L10597_signed_source_majorant/_proof|_proof]]: Signed mixtures of actual rotation clocks give exact rank bounds; dyadic approximation succeeds conditionally for a nonsingular source matrix.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) has
not received independent whole-statement review. Its scope is the statement
above; no ordinary unit-source supplier or solution of L526 is asserted.

**Dependency role.**
[[theory/g0_cycles/L10595_rotation_minimum_return/_index|L10595]] supplies
the strictly positive normalized solution operator and actual source rotation
equations. This result enlarges the available rank certificates, not the set
of already-proved ordinary returns.

The [[research/g0_cycles/higher_support_literal_descent/source_transport/source_clocks/height_selection/_index|height-selection sketch]] explains the role
of this result in the proposed ordinary-source descent and states the missing
input. Its [[research/g0_cycles/higher_support_literal_descent/source_transport/source_clocks/height_selection/evidence/_index|evidence contract]] gives
the exact finite inputs and replay limits. From the repository root run
`uv run --no-sync python -O wiki/research/g0_cycles/higher_support_literal_descent/source_transport/source_clocks/height_selection/evidence/main.py`. The checker uses exact arithmetic and remains active under
Python optimization; a finite check does not certify an infinite theorem.

## Roadmap

The stated result has no open clause. The positive ordinary unit-source
existence step remains open in the linked sketch.
