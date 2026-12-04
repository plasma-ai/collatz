# util

Optional numerical helpers retain complete integer source prefixes, perform modular phase reduction before floating evaluation, and check the finite boundary-update identities.

The helpers support `produce.py` and its declared finite-grid diagnostics.
They do not certify Haar integrals. Failed finite identities raise explicit
exceptions, also under optimized Python; the proof's exact rational checks
are separate in the owning `main.py`.
