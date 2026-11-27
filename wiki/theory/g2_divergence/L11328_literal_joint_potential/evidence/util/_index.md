---
name: theory/g2_divergence/L11328_literal_joint_potential/evidence/util
desc: "Self-contained integer arithmetic and finite enumerators used by the literal joint-renewal evidence entry point."
tags: []
sources: []
---

# Literal renewal evidence routines

These routines are invoked by the adjacent evidence entry point. They
reconstruct ordinary orbits, full depths, every declared literal row,
complete gcds, exact rational costs, and the finite alias/move components.
The `literal.py` module supplies the common native definitions.
`kappa.py` and `exact_floor.py` use integer-only price boxes.
Run `evidence/main.py` for the supported complete evidence procedure.
