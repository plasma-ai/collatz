---
name: theory/g0_cycles/L2305_phase_pencil_supplier
desc: "A literal rational cycle refutes every common-phase adjacent-edge pencil supplier without an ordinary-pair alternative."
tags: []
sources: []
id: "L2305"
statement: "For every primitive positive literal rational 3x+1 odd cycle with minimum above one, some exponent-one edge i to j=i+1 and some common annulus boundary b in (x_i,x_j] have either a nonzero primitive canonical triangle on {i,j,k} of norm below one, or two such nonzero triangles in that same pencil whose distinct two-prime norms differ by less than two. All actual labels k and all common phases are allowed; no ordinary-pair alternative is included."
status: "refuted"
tier: 0
depends_on: []
created: 2026-10-27T07:40:00Z
updated: 2026-12-09T08:08:24Z
---

# theory/g0_cycles/L2305_phase_pencil_supplier

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2305_phase_pencil_supplier/_refutation|_refutation]]: A literal rational cycle refutes every common-phase adjacent-edge pencil supplier without an ordinary-pair alternative.

[[theory/g0_cycles/L2305_phase_pencil_supplier/evidence/_index|evidence/]]: Exact executable evidence for the stated selector claim.

***

Allowing every common annulus phase does not make an adjacent-edge
canonical pencil a uniform strict-value or close-norm supplier. A held
primitive positive rational word defeats every such pencil.

The complete argument is in [[theory/g0_cycles/L2305_phase_pencil_supplier/_refutation|refutation]]. Its standing
is author-recorded, tier 0. No independent examination or integer-cycle
proof is claimed. The
[[research/g0_cycles/dyadic_hole_lifting/unit_selection/selector_analysis/_index|selector analysis]] explains its place in the
whole-target sketch and the remaining gap.

## Verification

Run the exact replay from the repository root:

```
uv run --no-sync python -O wiki/theory/g0_cycles/L2305_phase_pencil_supplier/evidence/main.py
```

The replay reconstructs literal sources and coefficient vectors. Exact zero
is retained as zero, never counted as a strict norm certificate.

## Roadmap

The stated refutation of common-phase adjacent-edge pencil suppliers is closed at author standing (tier 0; no independent review or Lean formalization). Constructing a surviving strict certificate family in [[research/g0_cycles/dyadic_hole_lifting/unit_selection/selector_analysis/_index|the selector analysis]] remains open.
