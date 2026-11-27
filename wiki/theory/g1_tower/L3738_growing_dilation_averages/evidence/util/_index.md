---
name: theory/g1_tower/L3738_growing_dilation_averages/evidence/util
desc: Optional numerical helpers retain complete integer source prefixes, perform modular phase reduction before floating evaluation, and check the finite boundary-update identities.
tags: []
sources: []
---

# util

***

The helpers support `produce.py` and its declared finite-grid diagnostics.
They do not certify Haar integrals. Failed finite identities raise explicit
exceptions, also under optimized Python; the proof's exact rational checks
are separate in the owning `main.py`.
